# PROJECT_CONTEXT.md

# Visual Teach & Repeat (VTR) UAV Localization System

## Overview

This repository implements a GPS-denied Visual Teach & Repeat (VTR) navigation system for UAVs.

The objective is to localize a drone without GPS by matching the current downward camera image with a previously recorded visual route.

The localization pipeline combines:

- CosPlace (Global Place Recognition)
- FAISS (Fast Candidate Retrieval)
- ORB Features (Local Feature Matching)
- RANSAC (Geometric Verification)

Later phases integrate:

- PX4
- MAVLink
- Gazebo / Isaac Sim
- Real UAV Hardware

---

# Project Goal

The final system should allow a UAV to:

1. Fly a route once (Teach Phase)
2. Store visual keyframes
3. Later fly the same route
4. Estimate its position using only:
   - Camera
   - IMU
5. Navigate without GPS.

---

# High Level Architecture

Teach Phase

Images
    ↓
CosPlace
    ↓
Global Descriptor
    ↓
FAISS Database

                +
                ORB Features

                ↓

Route Database

----------------------------------------

Repeat Phase

Current Image
      ↓
CosPlace
      ↓
FAISS
      ↓
Top-K Candidate Images
      ↓
ORB Matching
      ↓
RANSAC
      ↓
Best Match
      ↓
Estimated Pose
      ↓
Navigation
      ↓
MAVLink
      ↓
PX4

---

# Repository Structure

configs/
Configuration files.

data/
Input images, videos and datasets.

database/
FAISS indexes and search databases.

docs/
Project documentation.

localization/
Localization pipeline.

mapping/
Teach phase.

models/
Feature extraction models.

route_database/
Stored route metadata.

simulator/
Gazebo / Isaac Sim integration.

tests/
Testing scripts.

visualization/
Visualization and debugging.

---

# Important Files

mapping/build_route.py

Creates the route database.

Responsibilities:

- Read keyframes
- Extract ORB features
- Extract CosPlace descriptor
- Store metadata

----------------------------------------

mapping/route_database.py

Stores keyframes.

Each keyframe should contain:

- frame_id
- global_descriptor
- keypoints
- descriptors
- pose

----------------------------------------

models/feature_extractor.py

Wrapper around CosPlace.

Should be the ONLY place that directly exposes the feature extraction API.

----------------------------------------

models/cosplace.py

Loads CosPlace.

Should not contain application logic.

----------------------------------------

models/faiss_index.py

Wrapper around FAISS.

Responsible for:

- Building index
- Saving index
- Loading index
- Searching

----------------------------------------

localization/retrieval.py

Should ONLY perform:

Current Image

↓

CosPlace

↓

FAISS

↓

Top-K Retrieval

Nothing else.

----------------------------------------

localization/localize.py

Responsible for:

- Calling retrieval
- ORB Matching
- RANSAC
- Selecting best match
- Returning pose

It should NOT perform exhaustive database search.

---

# Design Philosophy

The architecture must remain modular.

Each module has exactly one responsibility.

Feature extraction
≠
Retrieval
≠
Verification
≠
Navigation

Avoid mixing responsibilities.

---

# Coding Principles

- Keep functions short.
- Prefer composition over duplication.
- Preserve existing APIs whenever possible.
- Make incremental changes.
- Maintain backwards compatibility.

---

# AI Development Rules

Always follow these rules.

1. Never rename files.

2. Never move files.

3. Never redesign the project.

4. Never delete working code.

5. Never replace working modules unless requested.

6. Modify only requested files.

7. Explain implementation before coding.

8. Keep changes minimal.

9. Preserve Git history.

10. Keep public interfaces stable.

11. Ask before making architectural changes.

12. If uncertain, stop and explain instead of guessing.

---

# Current Development Phase

Current milestone:

Implement CosPlace + FAISS retrieval.

Current tasks:

✓ CosPlace integration

✓ FAISS wrapper

□ Store global descriptors

□ Build FAISS database

□ Retrieval module

□ Replace exhaustive ORB search

Future tasks:

□ Gazebo camera

□ PX4 Offboard

□ MAVLink navigation

□ Real UAV deployment

---

# Things That Must NOT Change

Do NOT replace:

- ORB
- RANSAC
- CosPlace
- FAISS

unless explicitly instructed.

Do NOT introduce another architecture.

Do NOT rewrite the repository.

Do NOT move files.

Do NOT merge unrelated modules.

---

# Expected Workflow

Before modifying code:

1. Explain the implementation plan.

2. List files to modify.

3. Explain why each file is needed.

4. Make the smallest possible change.

5. Explain what changed.

6. Wait for confirmation before major refactoring.

---

# Long-Term Vision

The completed project should support:

- GPS-denied localization
- Offline visual mapping
- Teach & Repeat navigation
- Simulation in Gazebo / Isaac Sim
- PX4 integration
- Real-world autonomous flight
- Easy extension with additional VPR models (NetVLAD, EigenPlaces, SALAD) without changing the overall architecture.