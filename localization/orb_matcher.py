import cv2

orb = cv2.ORB_create(2000)

bf = cv2.BFMatcher(cv2.NORM_HAMMING)


def match(des1, des2):

    matches = bf.knnMatch(des1, des2, k=2)

    good = []

    for m, n in matches:
        if m.distance < 0.75 * n.distance:
            good.append(m)

    return good