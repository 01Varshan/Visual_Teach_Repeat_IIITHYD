import cv2
import numpy as np

from mapping.route_database import RouteDatabase
from localization.orb_matcher import orb, match
from localization.verification import verify

DB_FILE = "route_database/route.pkl"

db = RouteDatabase()
db.load(DB_FILE)


def find_best_match(image):

    # Extract ORB features from current frame
    kp, des = orb.detectAndCompute(image, None)

    if des is None:
        return None

    best_match = None
    best_inliers = 0
    best_good_matches = None
    best_mask = None

    # Search every stored keyframe
    for frame in db.keyframes:

        good_matches = match(des, frame["descriptors"])

        # Need enough correspondences before RANSAC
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

    return {
        "frame_id": best_match["frame_id"],
        "x": best_match["x"],
        "y": best_match["y"],
        "z": best_match["z"],

        # Statistics
        "inliers": best_inliers,
        "good_matches": len(best_good_matches),

        # Needed for visualization
        "query_keypoints": kp,
        "train_keypoints": best_match["keypoints"],
        "matches": best_good_matches,
        "mask": best_mask,
    }