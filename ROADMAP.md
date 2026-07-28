# ROADMAP.md

# Visual Teach & Repeat (VTR) Development Roadmap

---

# Project Vision

Develop a complete GPS-denied Visual Teach & Repeat navigation system for UAVs.

Final System:

Camera
        ↓
CosPlace
        ↓
FAISS
        ↓
Top-K Retrieval
        ↓
ORB Matching
        ↓
RANSAC
        ↓
Pose Estimation
        ↓
Navigation
        ↓
MAVLink
        ↓
PX4
        ↓
Real Drone

---

# Development Philosophy

Development is incremental.

Each phase must:

- Compile successfully
- Pass all previous tests
- Preserve backward compatibility
- Be committed before starting the next phase

Never skip phases.

Never combine multiple phases into one implementation.

---

# PHASE 0 — Environment Setup

Status:
✅ Complete

Deliverables:

- Python virtual environment
- CosPlace working
- FAISS installed
- ORB pipeline working
- Existing VTR demo functional

Acceptance Criteria:

- test_cosplace.py passes
- Existing demo runs successfully

---

# PHASE 1 — Route Database Enhancement

Status:
🟡 In Progress

Goal:

Extend the route database to store a global descriptor for every keyframe.

Files:

mapping/build_route.py

mapping/route_database.py

Deliverables:

- ORB features remain unchanged
- CosPlace descriptor extracted
- global_descriptor stored
- Existing database compatibility maintained

Do NOT:

- Build FAISS index
- Modify localization
- Modify retrieval

Acceptance Criteria:

Every keyframe contains:

{
    frame_id,
    global_descriptor,
    keypoints,
    descriptors,
    x,
    y,
    z
}

---

# PHASE 2 — FAISS Database

Status:
⬜ Pending

Goal:

Create a searchable FAISS index.

Files:

models/faiss_index.py

mapping/build_route.py

database/

Deliverables:

- Build FAISS index
- Save index
- Load index
- Verify search

Do NOT:

- Modify localization

Acceptance Criteria:

database/faiss.index exists

Nearest-neighbour search returns expected results.

---

# PHASE 3 — Retrieval Module

Status:
⬜ Pending

Goal:

Implement image retrieval.

Files:

localization/retrieval.py

Deliverables:

Current Image

↓

CosPlace

↓

FAISS

↓

Top-K IDs

Acceptance Criteria:

retrieve(image, k)

returns

Top-K candidate frame IDs

without ORB matching.

---

# PHASE 4 — Localization

Status:
⬜ Pending

Goal:

Replace exhaustive search.

Files:

localization/localize.py

Deliverables:

Current Image

↓

Top-K

↓

ORB

↓

RANSAC

↓

Best Match

↓

Pose

Acceptance Criteria:

No exhaustive database search.

Only Top-K candidates are verified.

---

# PHASE 5 — Pose Estimation

Status:
⬜ Pending

Goal:

Improve pose estimation.

Deliverables:

- Better pose refinement
- Confidence estimation
- Outlier rejection

Acceptance Criteria:

Stable localization over complete routes.

---

# PHASE 6 — Simulation

Status:
⬜ Pending

Goal:

Run the complete pipeline in simulation.

Platform:

Gazebo

Deliverables:

Gazebo Camera

↓

Localization

↓

Navigation

Acceptance Criteria:

Localization works on live simulator images.

---

# PHASE 7 — PX4 Integration

Status:
⬜ Pending

Goal:

Connect localization to PX4.

Deliverables:

Localization

↓

MAVLink

↓

PX4 Offboard

Acceptance Criteria:

Vehicle accepts localization-based navigation commands.

---

# PHASE 8 — Hardware Deployment

Status:
⬜ Pending

Goal:

Deploy on Jetson + Pixhawk.

Deliverables:

Downward Camera

↓

Localization

↓

Navigation

↓

Real Drone

Acceptance Criteria:

GPS-denied autonomous navigation.

---

# Testing Policy

Every phase must include testing.

Never proceed without verification.

Tests should be reproducible.

Regression tests must continue passing.

---

# AI Agent Instructions

Before implementing any phase:

1. Read PROJECT_CONTEXT.md
2. Read AGENT_RULES.md
3. Read ROADMAP.md

Always implement ONLY the current phase.

Never skip phases.

Never modify files outside the current phase unless approval is given.

Always explain the implementation plan before coding.

Always show the list of modified files.

Always preserve existing functionality.

Never perform repository-wide refactoring.

Never rename files.

Never move files.

Never introduce a new architecture.

---

# Git Workflow

Every completed phase:

git add .

git commit -m "<phase description>"

Example:

Phase 1 complete

↓

Commit

↓

Phase 2 begins

Never start a new phase with uncommitted code.

---

# Long-Term Objective

The completed repository should support:

✅ GPS-denied localization

✅ Teach & Repeat

✅ Offline route creation

✅ Fast visual retrieval

✅ Robust geometric verification

✅ PX4 integration

✅ Gazebo simulation

✅ Jetson deployment

✅ Real UAV autonomous flight

while maintaining a clean, modular architecture that can later support additional visual place recognition models (EigenPlaces, NetVLAD, SALAD, etc.) without requiring major architectural changes.