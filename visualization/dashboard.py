import cv2
import numpy as np

from visualization.minimap import draw_minimap


PANEL_W = 480
PANEL_H = 360
INFO_H = 190
MAP_H = 120


def _fit_panel(image, width=PANEL_W, height=PANEL_H):
    """Resize an image to a fixed dashboard panel size."""

    if image is None:
        return np.zeros((height, width, 3), dtype=np.uint8)

    return cv2.resize(image, (width, height))


def _title(image, text, color):
    """Draw panel title with dark background."""

    cv2.rectangle(
        image,
        (0, 0),
        (image.shape[1], 48),
        (0, 0, 0),
        -1,
    )

    cv2.putText(
        image,
        text,
        (15, 32),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.75,
        color,
        2,
        cv2.LINE_AA,
    )


def create_dashboard(
    live_frame,
    matched_frame,
    matches_frame,
    frame_no,
    route_idx,
    good_matches,
    inliers,
    fps,
    confidence,
    x=0.0,
    y=0.0,
    z=0.0,
    localization_time=0.0,
    total_route_points=10,
    localized=True,
):
    """
    Build complete Visual Teach & Repeat dashboard.

    Returns:
        numpy.ndarray containing final dashboard image.
    """

    # -------------------------------------------------------
    # TOP PANELS
    # -------------------------------------------------------

    live = _fit_panel(live_frame)
    matched = _fit_panel(matched_frame)
    matches = _fit_panel(matches_frame)

    _title(
        live,
        "REPEAT / QUERY",
        (0, 255, 255),
    )

    _title(
        matched,
        f"TEACH / KEYFRAME {route_idx}",
        (255, 255, 0),
    )

    _title(
        matches,
        "RANSAC INLIERS",
        (0, 255, 0),
    )

    top = cv2.hconcat(
        [live, matched, matches]
    )

    width = top.shape[1]

    # -------------------------------------------------------
    # INFORMATION PANEL
    # -------------------------------------------------------

    info = np.zeros(
        (INFO_H, width, 3),
        dtype=np.uint8,
    )

    status_text = (
        "LOCALIZED"
        if localized
        else "LOST"
    )

    status_color = (
        (0, 255, 0)
        if localized
        else (0, 0, 255)
    )

    # Status
    cv2.putText(
        info,
        status_text,
        (25, 42),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        status_color,
        2,
        cv2.LINE_AA,
    )

    # Column 1
    cv2.putText(
        info,
        f"Video Frame : {frame_no}",
        (25, 82),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    cv2.putText(
        info,
        f"Route KF    : {route_idx}",
        (25, 117),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    cv2.putText(
        info,
        f"Position    : X {x:.1f}  Y {y:.1f}  Z {z:.1f}",
        (25, 152),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    # Column 2
    col2 = 520

    cv2.putText(
        info,
        f"Good Matches : {good_matches}",
        (col2, 42),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    cv2.putText(
        info,
        f"RANSAC Inliers: {inliers}",
        (col2, 82),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    cv2.putText(
        info,
        f"Inlier Ratio  : {confidence:.1f} %",
        (col2, 122),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    # Column 3
    col3 = 1040

    cv2.putText(
        info,
        f"Display FPS : {fps:.1f}",
        (col3, 42),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    cv2.putText(
        info,
        f"Localization: {localization_time * 1000:.0f} ms",
        (col3, 82),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    cv2.putText(
        info,
        "ORB + RANSAC VTR",
        (col3, 122),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (0, 255, 255),
        2,
        cv2.LINE_AA,
    )

    # -------------------------------------------------------
    # MINIMAP / ROUTE PROGRESS
    # -------------------------------------------------------

    minimap = draw_minimap(
        width,
        MAP_H,
        route_idx,
        total_points=total_route_points,
    )

    cv2.putText(
        minimap,
        f"CURRENT KEYFRAME: {route_idx}",
        (width // 2 - 120, 28),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (0, 255, 0),
        2,
        cv2.LINE_AA,
    )

    # -------------------------------------------------------
    # FINAL DASHBOARD
    # -------------------------------------------------------

    dashboard = cv2.vconcat(
        [
            top,
            info,
            minimap,
        ]
    )

    return dashboard