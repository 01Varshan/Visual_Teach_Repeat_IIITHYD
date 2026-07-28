import cv2

from mapping.route_database import RouteDatabase
from localization.orb_matcher import orb, match
from localization.verification import verify
from localization.retrieval import retrieve

DB_FILE = "route_database/route.pkl"

db = RouteDatabase()
db.load(DB_FILE)

# Build a lookup dictionary for robust candidate retrieval
frame_lookup = {f["frame_id"]: f for f in db.keyframes}


def find_best_match(image):

    kp, des = orb.detectAndCompute(image, None)

    if des is None:
        return None

    candidate_frame_ids = retrieve(image, k=5)
    
    if not candidate_frame_ids:
        return None

    best_match = None
    best_inliers = 0
    best_good_matches = None
    best_mask = None

    for frame_id in candidate_frame_ids:
        frame = frame_lookup.get(frame_id)
        if frame is None:
            continue

        good_matches = match(des, frame["descriptors"])

        if len(good_matches) < 10:
            continue

        inliers, mask = verify(
            kp,
            frame["keypoints"],
            good_matches,
        )

        if inliers > best_inliers:
            best_inliers = inliers
            best_match = frame
            best_good_matches = good_matches
            best_mask = mask

    if best_match is None:
        return None

    train_keypoints = [
        cv2.KeyPoint(float(pt[0]), float(pt[1]), 20)
        for pt in best_match["keypoints"]
    ]

    return {
        "frame_id": best_match["frame_id"],
        "x": best_match["x"],
        "y": best_match["y"],
        "z": best_match["z"],
        "inliers": best_inliers,
        "good_matches": len(best_good_matches),
        "query_keypoints": kp,
        "train_keypoints": train_keypoints,
        "matches": best_good_matches,
        "mask": best_mask,
    }
