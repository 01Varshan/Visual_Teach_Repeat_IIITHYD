import cv2
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
sys.path.append(str(PROJECT_ROOT))
KEYFRAME_DIR = PROJECT_ROOT / "data" / "keyframes"

from localization.retrieval import retrieve
from localization.localize import find_best_match

def main():
    images = sorted(KEYFRAME_DIR.glob("*.jpg"))
    
    if not images:
        print("No images found in data/keyframes/")
        return

    # Warm-up to initialize lazy loaded models securely overhead-free
    warmup_img = cv2.imread(str(images[0]))
    if warmup_img is not None:
        retrieve(warmup_img, k=5)
        find_best_match(warmup_img)
    
    total_retrieval_time = 0.0
    total_localization_time = 0.0
    valid_images = 0

    print(f"Benchmarking timing over {len(images)} images...")

    for query_image_path in images:
        img = cv2.imread(str(query_image_path))
        if img is None:
            continue
            
        # Time FAISS Retrieval
        start_time = time.perf_counter()
        retrieve(img, k=5)
        total_retrieval_time += (time.perf_counter() - start_time)
        
        # Time Localization (full pipeline)
        start_time = time.perf_counter()
        find_best_match(img)
        total_localization_time += (time.perf_counter() - start_time)
        
        valid_images += 1
        
        if valid_images % 50 == 0:
            print(f"Processed {valid_images} / {len(images)} images...")

    if valid_images == 0:
        print("No valid images processed.")
        return

    avg_retrieval = (total_retrieval_time / valid_images) * 1000.0
    avg_localization = (total_localization_time / valid_images) * 1000.0

    print("\n" + "=" * 50)
    print(f"Average Retrieval Time    : {avg_retrieval:.2f} ms")
    print(f"Average Localization Time : {avg_localization:.2f} ms")
    print("=" * 50)

if __name__ == "__main__":
    main()
