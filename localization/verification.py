import cv2
import numpy as np


def verify(kp_query, kp_train, matches):

    if len(matches) < 10:
        return 0, None

    src_pts = np.float32(
        [kp_query[m.queryIdx].pt for m in matches]
    ).reshape(-1, 1, 2)

    dst_pts = np.float32(
        [kp_train[m.trainIdx] for m in matches]
    ).reshape(-1, 1, 2)

    H, mask = cv2.findHomography(
        src_pts,
        dst_pts,
        cv2.RANSAC,
        5.0,
    )

    if mask is None:
        return 0, None

    inliers = int(mask.sum())

    return inliers, mask.ravel().tolist()