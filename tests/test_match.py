import cv2

from localization.localize import find_best_match

image = cv2.imread("data/test.jpg")

if image is None:
    print("Failed to load image")
    exit()

result = find_best_match(image)

print(result)
