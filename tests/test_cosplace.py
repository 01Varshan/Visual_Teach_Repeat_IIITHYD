import cv2

from models.feature_extractor import FeatureExtractor

extractor = FeatureExtractor()

img = cv2.imread("data/test.jpg")

if img is None:
    print("Place any test image at data/test.jpg")
    exit()

desc = extractor.extract(img)

print("Descriptor shape:", desc.shape)
print(desc.dtype)
print(desc[0][:10])