import cv2
import sys
import time
import numpy as np
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
sys.path.append(str(PROJECT_ROOT))
KEYFRAME_DIR = PROJECT_ROOT / "data" / "keyframes"

from localization.retrieval import retrieve
from localization.localize import find_best_match

def extract_true_id(filename):
    try:
        return int(filename.stem.split('_')[-1])
    except:
        return -1

def main():
    images = sorted(KEYFRAME_DIR.glob("*.jpg"))
    
    if not images:
        print("No images found in data/keyframes/")
        return

    total_images = 0
    top1_success = 0
    top5_success = 0
    retrieval_failures = 0
    
    localization_success = 0
    localization_failures = 0
    
    total_retrieval_time = 0.0
    total_localization_time = 0.0

    for query_image_path in images:
        query_image_name = query_image_path.name
        img = cv2.imread(str(query_image_path))
        if img is None:
            continue
            
        true_id = extract_true_id(query_image_path)
        total_images += 1
        
        print("=" * 50)
        print(f"Image : {query_image_name} (True ID: {true_id})\n")
        
        # Retrieval
        start_time = time.perf_counter()
        top_k = retrieve(img, k=5)
        retrieval_time = (time.perf_counter() - start_time) * 1000.0
        total_retrieval_time += retrieval_time
        
        print("Retrieved Candidates:")
        for i, frame_id in enumerate(top_k):
            print(f"  Rank {i+1} : Frame {frame_id}")
        
        if not top_k:
            retrieval_failures += 1
        else:
            if top_k[0] == true_id:
                top1_success += 1
            if true_id in top_k:
                top5_success += 1
            else:
                retrieval_failures += 1
        
        print(f"\nRetrieval Time : {retrieval_time:.2f} ms\n")
        
        # Localization
        start_time = time.perf_counter()
        result = find_best_match(img)
        localization_time = (time.perf_counter() - start_time) * 1000.0
        total_localization_time += localization_time
        
        print("Best Match :\n")
        if result is None:
            print("None")
            localization_failures += 1
        else:
            frame_id = result.get('frame_id')
            if frame_id == true_id:
                localization_success += 1
            else:
                localization_failures += 1
                
            for k, v in result.items():
                if isinstance(v, (list, tuple)):
                    print(f"  {k} : <list, len={len(v)}>")
                elif isinstance(v, np.ndarray):
                    print(f"  {k} : <numpy.ndarray, shape={v.shape}>")
                else:
                    print(f"  {k} : {v}")
                    
        print(f"\nLocalization Time : {localization_time:.2f} ms")
        print("=" * 50)
        print()

    print("\n" + "#" * 50)
    print("PIPELINE SUMMARY")
    print("#" * 50)
    print(f"Total Images Processed   : {total_images}")
    print("-" * 50)
    print("Retrieval Metrics:")
    print(f"  Top-1 Success          : {top1_success}")
    print(f"  Top-5 Success          : {top5_success}")
    print(f"  Retrieval Failures     : {retrieval_failures}")
    if total_images > 0:
        print(f"  Top-1 Accuracy         : {(top1_success/total_images)*100:.2f}%")
        print(f"  Top-5 Accuracy         : {(top5_success/total_images)*100:.2f}%")
    print("-" * 50)
    print("Localization Metrics:")
    print(f"  Successful (Exact)     : {localization_success}")
    print(f"  Failures (None/Wrong)  : {localization_failures}")
    if total_images > 0:
        print(f"  Localization Accuracy  : {(localization_success/total_images)*100:.2f}%")
    print("-" * 50)
    print("Average Timings:")
    if total_images > 0:
        print(f"  Avg Retrieval Time     : {(total_retrieval_time/total_images):.2f} ms")
        print(f"  Avg Localization Time  : {(total_localization_time/total_images):.2f} ms")
    print("#" * 50)

if __name__ == "__main__":
    main()
