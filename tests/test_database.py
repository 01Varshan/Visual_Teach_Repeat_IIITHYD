import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
sys.path.append(str(PROJECT_ROOT))

from mapping.route_database import RouteDatabase
from models.faiss_index import FaissIndex

def main():
    db_file = PROJECT_ROOT / "route_database" / "route.pkl"
    faiss_file = PROJECT_ROOT / "database" / "faiss.index"
    
    print("=" * 50)
    print("Validating Route Database and FAISS Index")
    print("=" * 50)

    all_passed = True

    # 1. Check Route Database
    if not db_file.exists():
        print(f"[FAIL] Route database missing at {db_file}")
        return
        
    db = RouteDatabase()
    db.load(str(db_file))
    num_keyframes = len(db.keyframes)
    print(f"[OK] Loaded RouteDatabase with {num_keyframes} keyframes.")
    
    # 2. Check FAISS Index
    if not faiss_file.exists():
        print(f"[FAIL] FAISS index missing at {faiss_file}")
        return
        
    faiss_idx = FaissIndex()
    faiss_idx.load(str(faiss_file))
    
    ntotal = faiss_idx.index.ntotal
    dimension = faiss_idx.index.d
    
    print(f"[OK] Loaded FAISS Index with {ntotal} descriptors of dimension {dimension}.")
    
    # 3. Validate consistency
    print("-" * 50)
    if num_keyframes == ntotal:
        print(f"[OK] Consistency Check Passed: {num_keyframes} == {ntotal}")
    else:
        print(f"[FAIL] Consistency Mismatch: RouteDatabase has {num_keyframes} keyframes but FAISS index has {ntotal} descriptors.")
        all_passed = False
        
    # 4. Validate every keyframe
    print("-" * 50)
    print("Validating Keyframe Contents...")
    seen_frame_ids = set()
    invalid_frames = 0
    duplicate_frames = 0
    
    for i, frame in enumerate(db.keyframes):
        frame_valid = True
        
        # Check required keys (representing pose and metadata)
        required_keys = ["frame_id", "global_descriptor", "keypoints", "descriptors", "x", "y", "z"]
        for key in required_keys:
            if key not in frame:
                print(f"[FAIL] Frame {i} missing key: {key}")
                frame_valid = False
                
        if not frame_valid:
            invalid_frames += 1
            all_passed = False
            continue
            
        frame_id = frame["frame_id"]
        if frame_id in seen_frame_ids:
            print(f"[FAIL] Duplicate frame_id detected: {frame_id}")
            duplicate_frames += 1
            frame_valid = False
            all_passed = False
        seen_frame_ids.add(frame_id)
        
        # Check descriptors and keypoints validity
        if frame["descriptors"] is None or frame["keypoints"] is None:
            print(f"[FAIL] Frame {frame_id} has None descriptors or keypoints")
            frame_valid = False
            all_passed = False
        elif len(frame["keypoints"]) != len(frame["descriptors"]):
            print(f"[FAIL] Frame {frame_id}: Keypoints length ({len(frame['keypoints'])}) != Descriptors length ({len(frame['descriptors'])})")
            frame_valid = False
            all_passed = False
            
        if frame["global_descriptor"] is None or len(frame["global_descriptor"].shape) == 0:
            print(f"[FAIL] Frame {frame_id} has invalid global_descriptor")
            frame_valid = False
            all_passed = False
            
    if invalid_frames == 0 and duplicate_frames == 0:
        print(f"[OK] All {num_keyframes} keyframes contain valid data and unique frame IDs.")
        
    print("=" * 50)
    if all_passed:
        print("FINAL RESULT: PASS")
    else:
        print("FINAL RESULT: FAIL")
    print("=" * 50)

if __name__ == "__main__":
    main()
