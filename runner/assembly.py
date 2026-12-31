import json
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-3.5-flash-lite"

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "members_100.json"
REGISTRY = json.loads(DATA_PATH.read_text(encoding="utf-8"))
SPEAKER = REGISTRY["chief_speaker"]
BLOCS = REGISTRY["blocs"]

def ask_house(pitch: str) -> str:
    bloc_summary = "\n".join(
        f"- {b['id']} ({b['seats']} MPEs): {b['name']}" for b in BLOCS
    )
    prompt = f"""
You are {SPEAKER['name']}, {SPEAKER['title']} of APE (Assembly of Pitch Evaluation).
All 100 MPEs (representing 1,00,000 India-first and global personas) sit together:
{bloc_summary}

Pitch submitted by founder:
\"\"\"{pitch}\"\"\"

Issue Phase 1: Brief restatement + a numbered Notice of Questions (5 sharp cross-disciplinary questions tagged by seat ID, e.g., [FIN-04], [HW-08], [MEM-02]).
"""
    return client.models.generate_content(model=MODEL, contents=prompt).text

def vote_house(pitch: str, qa_transcript: str) -> dict:
    bloc_summary = "\n".join(f"{b['id']}: exactly {b['seats']} seats ({b['name']})" for b in BLOCS)
    prompt = f"""
You are {SPEAKER['name']}, tallying the independent 100-seat roll-call vote of APE.
Every MPE votes independently (split votes within blocs are expected).
Return ONLY valid JSON:
{{
  "blocs": [
    {{"id": "FIN", "aye": 9, "nay": 6, "reason": "one-line summary"}}
  ],
  "speaker_tiebreak": null,
  "verdict": "FEASIBLE | CONDITIONAL | NOT FEASIBLE",
  "top_fixes": ["fix 1", "fix 2", "fix 3"]
}}

Seat counts MUST match exactly:
{bloc_summary}

If total AYE == 50 and total NAY == 50, set "speaker_tiebreak" to "AYE" or "NAY".

Pitch: {pitch}
Q&A Transcript: {qa_transcript}
"""
    resp = client.models.generate_content(model=MODEL, contents=prompt).text
    cleaned = resp.strip().removeprefix("```json").removesuffix("```").strip()
    return json.loads(cleaned)

if __name__ == "__main__":
    print(f"=== APE: Assembly of Pitch Evaluation | Speaker: {SPEAKER['name']} ===")
    pitch = input("Enter your startup/app/hardware pitch: ").strip()
    questions = ask_house(pitch)
    print("\n--- NOTICE OF QUESTIONS ---\n", questions)

    answers = input("\nEnter your answers to the House: ").strip()
    result = vote_house(pitch, f"Q:\n{questions}\n\nA:\n{answers}")

    aye = sum(b["aye"] for b in result["blocs"])
    nay = sum(b["nay"] for b in result["blocs"])
    print(f"\n=== FINAL TALLY: {aye} AYE | {nay} NAY ===")
    if result.get("speaker_tiebreak"):
        print(f"TIE-BREAKER BY {SPEAKER['name']}: {result['speaker_tiebreak']}")
    print(f"VERDICT: {result['verdict']}")
    for b in result["blocs"]:
        print(f"  [{b['id']}] AYE {b['aye']} / NAY {b['nay']} — {b['reason']}")
    print("\nTop Fixes:", "; ".join(result["top_fixes"]))
