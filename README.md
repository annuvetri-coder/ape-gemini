# AIE & APE — Dual-Assembly 3D Startup Evaluation Chamber

A locked-viewport, two-stage AI evaluation chamber built with **Three.js**, **Web Speech API (two-way voice)**, and **Gemini (`gemini-3.5-flash-lite`)** via a secure Vercel serverless proxy (`api/evaluate.js`)—presided over by **Chief Speaker / Chairperson Yuvasankar Rajan P V**.

Founders start in **AIE** to validate a raw idea for their target region (Global, Country, State, or local city), then promote validated ideas straight into **APE** to face a 100-member parliament.

---

## 1. Two-Assembly Architecture

| Assembly | Layout | Size | Purpose | Voting Scale |
| :--- | :--- | :--- | :--- | :--- |
| **AIE — Assembly of Idea Evaluation** | **Westminster** (12 Left Bench vs. 12 Right Bench) | **24 Named Specialists** (`AIE-01` to `AIE-24`) | Regional suitability & feasibility check | Strictly **/24** (`APPROVE` / `REVISE`) |
| **APE — Assembly of Pitch Evaluation** | **180° Semicircular Hemicycle** (4 tiered rows) | **100 MPEs** across 9 blocs (`FIN`, `CON`, `TEC`, `REG`, `MKT`, `OPS`, `INV`, `IMP`, `SEC`) | Full pitch-deck cross-examination & defense | Strictly **/100** (`AYE` / `NAY`) |

---

## 2. Core Features

- **Locked-Viewport Command Center (`web/index.html`):** The 3D chamber stays permanently visible with a floating vote tally (`APPROVE / AYE`, `REVISE / NAY`, `PENDING`) and a docked proceedings transcript.
- **Sliding Phase & Q&A Wizard:**
  1. **Phase 1 (Intro):** Submit raw idea or pitch deck via text, voice, or PDF upload.
  2. **Phase 2 (Sliding Cross-Exam Q&A):** Automated 3D camera roll-call sweep reads questions aloud, then presents one question card at a time (`Q1` → `Next` → `Q2` → `Submit`).
  3. **Phase 3 (Auto Final Vote):** Moves automatically to the Final Roll Call Vote when debate rounds conclude (with manual override available).
- **One-Click AIE → APE Promotion:** Ideas approved in AIE (`13+/24`) unlock **Promote Validated Idea to APE (100 MPEs) →**, carrying over the idea summary and target region.
- **Secure Serverless AI (`api/evaluate.js`):** Keeps `GEMINI_API_KEY` inside Vercel Environment Variables instead of exposing it in client-side code.
- **Per-User History & XSS Hardening:** Saved sessions in `localStorage` are scoped by founder email ID and rendered with HTML escaping.

---

## 3. Project Structure

```text
ape-gemini/
├── README.md        # Documentation
├── api/
│   └── evaluate.js  # Vercel serverless proxy holding GEMINI_API_KEY
├── web/
│   └── index.html   # Locked-viewport 3D chamber (AIE Westminster & APE Hemicycle)
├── runner/
│   └── assembly.py  # Local Python CLI runner with optional env-based SMTP
├── data/
└── prompts/
