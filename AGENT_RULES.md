# Visual Teach & Repeat Development Rules

This repository implements a Visual Teach & Repeat (VTR) UAV localization system.

## Goals
- GPS-denied localization.
- CosPlace for global retrieval.
- FAISS for candidate search.
- ORB + RANSAC for geometric verification.
- PX4 + MAVLink integration later.

## Rules

1. Never rename files.
2. Never move files.
3. Never redesign the architecture.
4. Never delete working code.
5. Modify only the requested files.
6. Prefer extending existing code.
7. Keep ORB verification unchanged unless explicitly instructed.
8. Keep RANSAC unchanged unless explicitly instructed.
9. Make the smallest possible change.
10. Explain the implementation plan before editing.
11. If another file must be modified, explain why first.
12. Preserve backward compatibility whenever possible.