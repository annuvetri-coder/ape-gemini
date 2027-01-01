# AIE & APE — Dual-Assembly 3D Startup Evaluation Chamber

A browser-based, two-stage AI evaluation chamber built with **Three.js**, **Web Speech API (two-way voice)**, and **Gemini (`gemini-3.5-flash-lite`)**—presided over by **Chief Speaker / Chairperson Yuvasankar Rajan P V**.

Founders start in **AIE** to validate a raw idea for their target region (Global, Country, State, or local city), then bring their refined pitch deck into **APE** to face a 100-member parliament.

---

## 1. Two-Assembly Architecture

| Assembly | Layout | Size | Purpose | Voting Scale |
| :--- | :--- | :--- | :--- | :--- |
| **AIE — Assembly of Idea Evaluation** | **Westminster** (12 Left Bench vs. 12 Right Bench, Chair at back, Founders at front) | **24 Named Specialists** (`AIE-01` to `AIE-24`, 1 per field) | Regional suitability & feasibility check for a selected market/city | Strictly **/24** (`APPROVE` / `REVISE`) |
| **APE — Assembly of Pitch Evaluation** | **180° Semicircular Hemicycle** (4 tiered rows: 18 / 22 / 28 / 32) | **100 MPEs** across 9 blocs (`FIN`, `CON`, `TEC`, `REG`, `MKT`, `OPS`, `INV`, `IMP`, `SEC`) | Full pitch-deck cross-examination & defense | Strictly **/100** (`AYE` / `NAY`) |

---

## 2. Core Features (`web/index.html`)

- **Founder Login / Sign-Up Gate:**
  - **Log In:** Enter Founder Email ID and select which chamber to enter (**AIE** or **APE**).
  - **Sign Up:** Register Startup Name, Founder Name, Founder Email ID, and optional Co-founder details (saved in browser `localStorage`).
- **Two-Phase Parliamentary Flow:**
  1. **Phase 1 — Introduction & Initial Opinion:** Submit a pitch/idea via text, voice, or PDF deck upload. The Assembly outputs its initial opinion and questions.
  2. **Phase 2 — Per-Question Answer Cards:** Each generated question appears as its own **Q1 / Q2 / Q3 card** with an individual text box and **`🎤 Speak`** microphone button. Includes optional **+60s Extended Time** countdown.
  3. **Speaker-Only Final Vote:** The **Call Final Vote** button stays locked until Phase 1 and at least one Phase 2 answer round are complete.
- **Named 24-Seat AIE Council (`AIE-01` to `AIE-24`):** Click any Westminster pod to inspect the specialist's seat ID, name, department, and expertise bio—and hear their introduction aloud.
- **Two-Way Voice:** Built-in browser Text-to-Speech (`speechSynthesis`) with distinct pitch/rate profiles per bloc, paired with Speech-to-Text (`SpeechRecognition`) for hands-free answering.
- **Live AI & Demo Mode:** Paste a Gemini API key from Google AI Studio into the browser tab (stored only in memory, never committed to GitHub) for tailored evaluations, or leave blank to test offline in Demo Mode.
- **Export & Email:** Download the complete session transcript as a `.txt` file, or open a pre-filled `mailto:` draft to email questions to the founder and co-founder(s).

---

## 3. Project Structure

```text
ape-gemini/
├── README.md        # Repository overview and usage guide
├── web/
│   └── index.html   # All-in-one 3D chamber (Login, AIE Westminster, APE Hemicycle)
├── runner/
│   └── assembly.py  # Local Python runner
├── data/
└── prompts/
