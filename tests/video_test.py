import cv2
import os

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

            frame_small = cv2.resize(frame, (640, 360))
            keyframe_small = cv2.resize(keyframe, (640, 360))

            combined = cv2.hconcat([frame_small, keyframe_small])

            cv2.putText(
                combined,
                f"Frame: {best_frame}",
                (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2,
            )

            cv2.putText(
                combined,
                f"Inliers: {inliers}",
                (20, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2,
            )

            cv2.putText(
                combined,
                f"X:{x:.1f}  Y:{y:.1f}  Z:{z:.1f}",
                (20, 105),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2,
            )

            output_path = os.path.join(
                RESULT_DIR,
                f"match_{frame_no:05d}.jpg"
            )

            cv2.imwrite(output_path, combined)

    frame_no += 1

cap.release()

print("\nLocalization complete.")
print(f"Results saved in: {RESULT_DIR}")