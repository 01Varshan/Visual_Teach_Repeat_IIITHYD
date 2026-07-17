import cv2
import os
import numpy as np

from localization.localize import find_best_match

VIDEO = "data/route_video.mp4"
KEYFRAME_DIR = "data/keyframes"
RESULT_DIR = "data/results"

os.makedirs(RESULT_DIR, exist_ok=True)

cap = cv2.VideoCapture(VIDEO)

frame_no = 0

while cap.isOpened():

    ret, frame = cap.read()

    if not ret:
        break

    # Process every 15th frame
    if frame_no % 15 == 0:

        result = find_best_match(frame)

        if result is None:
            frame_no += 1
            continue

        best_frame = result["frame_id"]
        inliers = result["inliers"]
        good_matches = result["good_matches"]
        x = result["x"]
        y = result["y"]
        z = result["z"]

        print(
            f"Video Frame {frame_no:05d} ---> "
            f"Route Frame {best_frame} | "
            f"Position=({x:.2f}, {y:.2f}, {z:.2f}) | "
            f"Inliers={inliers}"
        )

        keyframe_path = os.path.join(
            KEYFRAME_DIR,
            f"frame_{best_frame:05d}.jpg"
        )

        keyframe = cv2.imread(keyframe_path)

        if keyframe is not None:

            mask = result["mask"]

            if mask is not None:
                mask = np.array(mask).ravel().astype(int).tolist()

            draw_params = dict(
                matchColor=(0, 255, 0),
                singlePointColor=(255, 0, 0),
                matchesMask=mask,
                flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS,
            )

            match_img = cv2.drawMatches(
                frame,
                result["query_keypoints"],
                keyframe,
                result["train_keypoints"],
                result["matches"],
                None,
                **draw_params
            )

            cv2.putText(
                match_img,
                f"Route Frame : {best_frame}",
                (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2,
            )

            cv2.putText(
                match_img,
                f"Inliers : {inliers}",
                (20, 75),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2,
            )

            cv2.putText(
                match_img,
                f"Good Matches : {good_matches}",
                (20, 115),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2,
            )

            output_path = os.path.join(
                RESULT_DIR,
                f"match_{frame_no:05d}.jpg"
            )

            cv2.imwrite(output_path, match_img)

    frame_no += 1

cap.release()

print("\nLocalization complete.")
print(f"Results saved in: {RESULT_DIR}")
