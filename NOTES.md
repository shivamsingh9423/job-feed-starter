# Implementation notes
- Fixed case-insensitive city aliases and duplicate matching, and use the lowest experience-range value.
- Added `search(...)` with city and role filters, optional fresher filtering, and newest-first ordering.
- Added a FastAPI `GET /jobs` endpoint; `q` maps to the role filter.
