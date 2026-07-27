import cv2
import os
import time
import numpy as np

from localization.localize import find_best_match
from visualization.dashboard import create_dashboard
from visualization.recorder import DashboardRecorder


VIDEO_PATH = "data/route_video.mp4"
KEYFRAME_DIR = "data/keyframes"

OUTPUT_VIDEO = "data/vtr_demo.mp4"

PROCESS_EVERY_N_FRAMES = 15

MIN_INLIERS = 20

TOTAL_ROUTE_POINTS = 10


# ------------------------------------------------------------
# OPEN VIDEO
# ------------------------------------------------------------

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    raise RuntimeError(
        f"Could not open {VIDEO_PATH}"
    )


source_fps = cap.get(cv2.CAP_PROP_FPS)

if source_fps <= 0:
    source_fps = 30.0


print("=" * 65)
print("VISUAL TEACH & REPEAT")
print("ORB + RANSAC VISUAL LOCALIZATION")
print("=" * 65)
print(f"Input          : {VIDEO_PATH}")
print(f"Source FPS     : {source_fps:.2f}")
print(f"Localization   : every {PROCESS_EVERY_N_FRAMES} frames")
print(f"Output         : {OUTPUT_VIDEO}")
print("=" * 65)


# ------------------------------------------------------------
# STATE
# ------------------------------------------------------------

frame_no = 0

last_result = None
last_keyframe = None
last_matches_frame = None

last_localization_time = 0.0

previous_time = time.time()

recorder = None


# ------------------------------------------------------------
# MAIN LOOP
# ------------------------------------------------------------

while True:

    ret, frame = cap.read()

    if not ret:
        break


    # ========================================================
    # LOCALIZATION
    # ========================================================

    if frame_no % PROCESS_EVERY_N_FRAMES == 0:

        localization_start = time.time()

        result = find_best_match(frame)

        last_localization_time = (
            time.time() - localization_start
        )


        if result is not None:

            route_idx = result["frame_id"]

            keyframe_path = os.path.join(
                KEYFRAME_DIR,
                f"frame_{route_idx:05d}.jpg",
            )

            keyframe = cv2.imread(
                keyframe_path
            )


            if keyframe is not None:

                mask = result["mask"]

                if mask is not None:

                    mask = (
                        np.array(mask)
                        .ravel()
                        .astype(int)
                        .tolist()
                    )


                # ============================================
                # DRAW GEOMETRICALLY VERIFIED INLIERS
                # ============================================

                draw_params = dict(
                    matchColor=(0, 255, 0),
                    singlePointColor=None,
                    matchesMask=mask,
                    flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS,
                )


                matches_frame = cv2.drawMatches(
                    frame,
                    result["query_keypoints"],
                    keyframe,
                    result["train_keypoints"],
                    result["matches"],
                    None,
                    **draw_params,
                )


                last_result = result

                last_keyframe = keyframe.copy()

                last_matches_frame = matches_frame.copy()


                good_matches = result[
                    "good_matches"
                ]

                inliers = result[
                    "inliers"
                ]


                if good_matches > 0:

                    ratio = (
                        inliers
                        / good_matches
                        * 100.0
                    )

                else:

                    ratio = 0.0


                print(
                    f"Frame {frame_no:05d} -> "
                    f"KF {route_idx:02d} | "
                    f"Matches {good_matches:4d} | "
                    f"Inliers {inliers:4d} | "
                    f"Ratio {ratio:5.1f}% | "
                    f"{last_localization_time * 1000:6.1f} ms"
                )


    # ========================================================
    # FPS
    # ========================================================

    now = time.time()

    delta = now - previous_time

    previous_time = now


    if delta > 0:

        display_fps = 1.0 / delta

    else:

        display_fps = 0.0


    # ========================================================
    # WAITING STATE
    # ========================================================

    if (
        last_result is None
        or last_keyframe is None
        or last_matches_frame is None
    ):

        cv2.imshow(
            "Visual Teach & Repeat",
            cv2.resize(
                frame,
                (960, 540)
            )
        )

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q") or key == 27:
            break

        frame_no += 1

        continue


    # ========================================================
    # RESULT VALUES
    # ========================================================

    route_idx = last_result[
        "frame_id"
    ]

    good_matches = last_result[
        "good_matches"
    ]

    inliers = last_result[
        "inliers"
    ]

    x = last_result["x"]
    y = last_result["y"]
    z = last_result["z"]


    if good_matches > 0:

        confidence = (
            inliers
            / good_matches
            * 100.0
        )

    else:

        confidence = 0.0


    localized = (
        inliers >= MIN_INLIERS
    )


    # ========================================================
    # DASHBOARD
    # ========================================================

    dashboard = create_dashboard(
        live_frame=frame,
        matched_frame=last_keyframe,
        matches_frame=last_matches_frame,
        frame_no=frame_no,
        route_idx=route_idx,
        good_matches=good_matches,
        inliers=inliers,
        fps=display_fps,
        confidence=confidence,
        x=x,
        y=y,
        z=z,
        localization_time=last_localization_time,
        total_route_points=TOTAL_ROUTE_POINTS,
        localized=localized,
    )


    # ========================================================
    # CREATE VIDEO WRITER FROM ACTUAL DASHBOARD SIZE
    # ========================================================

    if recorder is None:

        height, width = dashboard.shape[:2]

        recorder = DashboardRecorder(
            OUTPUT_VIDEO,
            width,
            height,
            fps=source_fps,
        )

        print()
        print(
            f"Recording dashboard: "
            f"{width}x{height} @ "
            f"{source_fps:.1f} FPS"
        )
        print()


    # ========================================================
    # RECORD
    # ========================================================

    recorder.write(
        dashboard
    )


    # ========================================================
    # DISPLAY
    # ========================================================

    # Dashboard is 1440 pixels wide.
    # Resize only for screen display.
    display_width = 1200

    scale = (
        display_width
        / dashboard.shape[1]
    )

    display_height = int(
        dashboard.shape[0]
        * scale
    )

    screen = cv2.resize(
        dashboard,
        (
            display_width,
            display_height,
        ),
    )


    cv2.imshow(
        "Visual Teach & Repeat",
        screen
    )


    # ========================================================
    # KEYBOARD
    # ========================================================

    key = cv2.waitKey(1) & 0xFF


    if key == ord("q") or key == 27:
        break


    frame_no += 1


# ------------------------------------------------------------
# CLEANUP
# ------------------------------------------------------------

cap.release()


if recorder is not None:
    recorder.close()


cv2.destroyAllWindows()


print()
print("=" * 65)
print("VTR DEMO COMPLETE")
print("=" * 65)
print(f"Output video: {OUTPUT_VIDEO}")
print("=" * 65)