import cv2
import numpy as np


def draw_minimap(width, height, current_index, total_points=100):

    img = np.zeros((height, width, 3), dtype=np.uint8)

    y = height // 2

    start_x = 40
    end_x = width - 40

    cv2.line(img,
             (start_x, y),
             (end_x, y),
             (255,255,255),
             2)

    for i in range(total_points):

        x = int(start_x + (end_x-start_x)*(i/(total_points-1)))

        cv2.circle(img,
                   (x,y),
                   3,
                   (255,255,255),
                   -1)

    current_index = max(0,min(current_index,total_points-1))

    marker_x = int(start_x+(end_x-start_x)*(current_index/(total_points-1)))

    cv2.circle(img,
               (marker_x,y),
               10,
               (0,255,0),
               -1)

    cv2.putText(img,
                "START",
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255,255,255),
                2)

    cv2.putText(img,
                "GOAL",
                (width-90,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255,255,255),
                2)

    return img
