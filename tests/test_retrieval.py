import cv2
import sys
from pathlib import Path

# Add project root to path for imports
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.append(str(PROJECT_ROOT))
KEYFRAME_DIR = PROJECT_ROOT / "data" / "keyframes"

from localization.retrieval import retrieve

def main():
    images = sorted(KEYFRAME_DIR.glob("*.jpg"))
    if not images:
        print("No images found in data/keyframes/")
        return

    query_image_path = images[min(5, len(images) - 1)]
    query_image_name = query_image_path.name
    
    img = cv2.imread(str(query_image_path))
    if img is None:
        print(f"Failed to load image: {query_image_path}")
        return

    print("-" * 34)
    print(f"Query : {query_image_name}")
    
    top_k = retrieve(img, k=5)
    
    print("Retrieved Candidates:")
    for i, frame_id in enumerate(top_k):
        print(f"  Rank {i+1} : Frame {frame_id}")
    print("-" * 34)

if __name__ == "__main__":
    main()