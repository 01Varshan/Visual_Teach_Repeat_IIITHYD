# 🚁 Visual Teach & Repeat (VTR)

<p align="center">

![Python](https://img.shields.io/badge/Python-3.12-blue)
![ROS2](https://img.shields.io/badge/ROS2-Jazzy-success)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green)
![Gazebo](https://img.shields.io/badge/Gazebo-Harmonic-orange)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420)
![License](https://img.shields.io/badge/License-MIT-yellow)

</p>

---

# GPS-Denied Visual Localization for Autonomous UAV Navigation

A lightweight **Visual Teach & Repeat (VTR)** pipeline for autonomous UAV navigation in **GPS-denied environments** using classical computer vision.

The system enables a drone to localize itself by matching live camera images against a previously recorded route, making it suitable for indoor navigation, tunnels, warehouses, mines, disaster-response environments, and GPS-denied missions.

This repository is being developed as part of research work in autonomous aerial robotics.

---

# ✨ Features

- ORB Feature Extraction
- Brute Force Descriptor Matching
- Lowe Ratio Test
- RANSAC Geometric Verification
- Visual Place Recognition
- Route Database Generation
- Offline Localization
- ROS2 Compatible Architecture
- Gazebo Simulation Support
- Jetson Orin Nano Deployment Ready

---

# Project Overview

The project follows the classical **Teach & Repeat** navigation paradigm.

### Teach Phase

A camera traverses an environment once.

During this traversal:

- Images are captured
- ORB keypoints are extracted
- Feature descriptors are computed
- Route database is generated

---

### Repeat Phase

During a second traversal:

- Live camera frames are received
- ORB features are extracted
- Descriptors are matched
- Best matching keyframe is selected
- RANSAC verifies geometric consistency
- Estimated location is returned

The drone can therefore localize itself without requiring GPS.

---

# Why Visual Teach & Repeat?

Traditional GPS navigation suffers from:

- Indoor environments
- Dense urban canyons
- Underground tunnels
- Forests
- Disaster sites
- Military denied environments

Visual localization provides a robust alternative using only onboard vision.

---

# Repository Structure

```text
Visual_Teach_Repeat_IIITHYD/

├── configs/
├── data/
├── docs/
├── localization/
├── mapping/
├── models/
├── route_database/
├── simulator/
├── tests/
├── ui/
└── README.md
```
---

# System Architecture

```text
                   ┌────────────────────────┐
                   │     Live Camera Feed   │
                   └────────────┬───────────┘
                                │
                                ▼
                    ORB Feature Extraction
                                │
                                ▼
                     Descriptor Computation
                                │
                                ▼
                 Brute Force Feature Matching
                                │
                                ▼
                     Lowe Ratio Test (0.75)
                                │
                                ▼
                  RANSAC Geometric Verification
                                │
                                ▼
                  Best Matching Route Keyframe
                                │
                                ▼
                  Estimated Drone Localization
```

---

# Localization Pipeline

The localization pipeline consists of the following stages:

## 1. Feature Extraction

For every incoming image, ORB detects salient keypoints and computes binary descriptors.

**Output**

- Image keypoints
- ORB descriptors

---

## 2. Descriptor Matching

Descriptors are matched against the pre-recorded route database using a Brute Force Matcher with Hamming distance.

This identifies visually similar keyframes.

---

## 3. Lowe Ratio Test

To reject ambiguous matches, Lowe's Ratio Test is applied.

Only matches satisfying

```
distance(best) < 0.75 × distance(second_best)
```

are retained.

---

## 4. RANSAC Verification

The remaining correspondences are geometrically verified using RANSAC homography estimation.

This removes outliers caused by repetitive textures and incorrect feature matches.

---

## 5. Localization

The route image with the highest verified inlier count is selected as the estimated location.

---

# Algorithms Used

| Algorithm | Purpose |
|------------|---------|
| ORB | Feature Extraction |
| Hamming Distance | Descriptor Similarity |
| Brute Force Matcher | Descriptor Matching |
| Lowe Ratio Test | False Match Rejection |
| RANSAC | Geometric Verification |
| OpenCV | Computer Vision Framework |

---

# Installation

Clone the repository

```bash
git clone git@github.com:01Varshan/Visual_Teach_Repeat_IIITHYD.git

cd Visual_Teach_Repeat_IIITHYD
```

Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Pipeline

## Build Route Database

```bash
python mapping/build_route.py
```

---

## Localize an Image

```bash
python tests/test_match.py
```

---

## Run Video Localization

```bash
python tests/video_test.py
```

---

# Example Results

The current implementation successfully:

- Extracts ORB features
- Matches descriptors
- Performs geometric verification
- Localizes frames against a prerecorded route
- Produces feature match visualizations

Example output:

```
Frame 0   → Route 0
Frame 30  → Route 1
Frame 60  → Route 2
...
Frame 525 → Route 9
```

Generated visualizations are stored in:

```
data/results/
```

---

# Future Work

- Visual Odometry Integration
- Full 6-DoF Pose Estimation
- Loop Closure Detection
- ROS2 Localization Node
- PX4 Offboard Integration
- Jetson Orin Nano Optimization
- Real-Time UAV Flight Tests
- Multi-Camera Localization
- Dense Mapping
- Deep Learning Based Place Recognition

---

# Contributing

Contributions are welcome through pull requests, feature suggestions, and issue reports.

---

# License

This project is released under the MIT License.

---

# Acknowledgements

- OpenCV
- ROS 2
- Gazebo Harmonic
- PX4 Autopilot
- ORB Feature Matching Research Community
