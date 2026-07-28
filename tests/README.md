# Tests for Visual Teach & Repeat

This directory contains the testing suite for verifying FAISS retrieval, localization, and full pipeline functionality.

## Files and Purpose

- **`test_retrieval.py`**  
  Verifies that FAISS retrieval is working correctly. It loads a keyframe, runs retrieval to get Top-K candidate frame IDs, and prints the ranked result.
  
- **`test_localization.py`**  
  Verifies the complete localization pipeline on a single keyframe. It attempts to find the best match and prints the complete result object safely (summarizing arrays).
  
- **`test_pipeline.py`**  
  End-to-end testing script. Automatically iterates over all keyframes, runs the full pipeline, and generates a summary with Top-1/Top-5 success, retrieval failures, localization metrics, and average timings.
  
- **`test_timing.py`**  
  Performance benchmarking script. Performs a warm-up and iterates over all keyframes to compute average overhead-free execution times for retrieval and localization in milliseconds.
  
- **`test_database.py`**  
  Validates the integrity and consistency of the generated route database and FAISS index by ensuring the number of keyframes matches the number of indexed descriptors. Validates the existence of `frame_id`, `global_descriptor`, `descriptors`, `keypoints`, `x`, `y`, and `z` keys as well as no duplicate IDs.

## How to Execute

These scripts must be executed from the **root directory** of the project so that paths are resolved correctly.

```bash
# Test Retrieval
python3 tests/test_retrieval.py

# Test Localization
python3 tests/test_localization.py

# End-to-End Pipeline
python3 tests/test_pipeline.py

# Performance Benchmark
python3 tests/test_timing.py

# Database Consistency Validation
python3 tests/test_database.py
```
