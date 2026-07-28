import cv2
import sys
import numpy as np
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
sys.path.append(str(PROJECT_ROOT))
KEYFRAME_DIR = PROJECT_ROOT / "data" / "keyframes"

from localization.localize import find_best_match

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
    print(f"Query : {query_image_name}\n")
    print("Localization Result\n")

    result = find_best_match(img)
    
    if result is None:
        print("No match found.")
    else:
        for k, v in result.items():
            # Format outputs elegantly to avoid dumping huge arrays in the terminal
            if isinstance(v, (list, tuple)):
                print(f"  {k} : <list, len={len(v)}>")
            elif isinstance(v, np.ndarray):
                print(f"  {k} : <numpy.ndarray, shape={v.shape}>")
            else:
                print(f"  {k} : {v}")
        
    print("-" * 34)

if __name__ == "__main__":
    main()
