# APE — Assembly of Pitch Evaluation for Gemini

A **100-seat cross-disciplinary parliamentary pitch panel** representing **1,00,000 India-first, globally scalable personas** (1,000 personas per **MPE — Member of Pitch Evaluation**).

- **Chief Speaker:** Yuvasankar Rajan P V (Yuva)
- **Strict Independence:** Blocs are only for seating. Every MPE votes independently (`AYE` / `NAY`).
- **Tie-Breaker:** If the House ties **50–50**, the Chief Speaker casts the deciding vote.

## Seat Allocation (100 MPEs Total)
FIN (15) · CON (15) · INV (12) · SW (12) · HW (12) · SPT (10) · MKT (10) · POL (8) · MEM (6)

## Quick Start
1. **2D Parliamentary Chamber (Zero setup):** Double-click `web/index.html` to open it in Chrome/Edge. Works immediately in Demo Mode, or paste a Gemini API key from Google AI Studio (`aistudio.google.com`).
2. **Python CLI Runner:**
   ```powershell
   pip install google-genai python-dotenv
   Copy-Item .env.example .env
   python runner/assembly.py
