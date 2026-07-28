from models.feature_extractor import FeatureExtractor
from models.faiss_index import FaissIndex
import cv2
import os
import faiss
import numpy as np

from mapping.route_database import RouteDatabase

KEYFRAME_DIR = "data/keyframes"
DB_FILE = "route_database/route.pkl"
FAISS_DB_FILE = "database/faiss.index"

orb = cv2.ORB_create(2000)

feature_extractor = FeatureExtractor()
db = RouteDatabase()

images = sorted(os.listdir(KEYFRAME_DIR))

global_descriptors = []

for idx, image_name in enumerate(images):

    image_path = os.path.join(KEYFRAME_DIR, image_name)

    image = cv2.imread(image_path)

    if image is None:
        continue

    kp, des = orb.detectAndCompute(image, None)

    if des is None:
        continue

    # Store only the (x, y) coordinates of every keypoint
    kp_points = [k.pt for k in kp]

    # Extract global descriptor using CosPlace
    global_descriptor = feature_extractor.extract(image)
    global_descriptors.append(global_descriptor)

    db.add_keyframe(
        frame_id=idx,
        global_descriptor=global_descriptor,
        keypoints=kp_points,
        descriptors=des,
        x=float(idx),     # Placeholder X (later from Isaac Sim)
        y=0.0,            # Placeholder Y
        z=30.0            # Placeholder Z
    )

    print(f"Processed {image_name}")

db.save(DB_FILE)

if global_descriptors:
    descriptors_matrix = np.vstack(global_descriptors).astype(np.float32)
    faiss.normalize_L2(descriptors_matrix)
    
    dimension = descriptors_matrix.shape[1]
    faiss_index = FaissIndex(dimension)
    faiss_index.add(descriptors_matrix)
    
    os.makedirs(os.path.dirname(FAISS_DB_FILE), exist_ok=True)
    faiss_index.save(FAISS_DB_FILE)
    print(f"FAISS index saved to {FAISS_DB_FILE}")
    print(f"Indexed descriptors: {descriptors_matrix.shape[0]}")
    print(f"Descriptor dimension: {dimension}")

print(f"\nRoute database saved to {DB_FILE}")
print(f"Total keyframes: {len(db.keyframes)}")
