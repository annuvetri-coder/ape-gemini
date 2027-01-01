import os
import json
import smtplib
import datetime
import urllib.request
import urllib.error
from email.message import EmailMessage

MODEL_NAME = "gemini-3.5-flash-lite"

AIE_COUNCIL = [
    ("AIE-01", "Dr. Arvind Krishnan", "Macroeconomics & Currency"),
    ("AIE-02", "CA Meenakshi Sundaram", "Unit Economics & Pricing"),
    ("AIE-03", "Adv. Raghavendra Rao", "Regulatory, Tax & Compliance"),
    ("AIE-04", "Er. Karthik Subramanian", "Urban/Rural Infrastructure"),
    ("AIE-05", "Dr. Ananya Sharma", "Culture, Language & Behavior"),
    ("AIE-06", "Prof. Vivek Deshmukh", "Demographics & Income"),
    ("AIE-07", "Shreya Nair", "Go-To-Market & Distribution"),
    ("AIE-08", "Vikramaditya Joshi", "Competition & Incumbents"),
    ("AIE-09", "Suresh Babu Reddy", "Supply Chain & Logistics"),
    ("AIE-10", "Dr. Rajeshwari Iyer", "Hardware & Manufacturing"),
    ("AIE-11", "Nikhil Verma", "AI, Data & Automation"),
    ("AIE-12", "Priyanka Kulkarni", "Software, Cloud & Mobile"),
    ("AIE-13", "Siddharth Menon", "Cybersecurity & Privacy"),
    ("AIE-14", "Deepak Agarwal", "Payments & FinTech"),
    ("AIE-15", "Kavitha Natarajan", "Talent, Labor & Skills"),
    ("AIE-16", "Dr. Harish Chandra", "Climate & Sustainability"),
    ("AIE-17", "Dr. Nandini Chatterjee", "Healthcare & Safety"),
    ("AIE-18", "Prof. Prakash Mishra", "Education & Adoption"),
    ("AIE-19", "Ramesh Gowda", "Agri, Food & Cold Chain"),
    ("AIE-20", "Lakshmi Narayanan", "Trade, Export & Policy"),
    ("AIE-21", "Devika Patel", "Brand & Local Trust"),
    ("AIE-22", "Adv. Manoj Tiwari", "IP & Defensibility"),
    ("AIE-23", "Ashwin Malhotra", "Local Capital & Angels"),
    ("AIE-24", "Dr. Gayathri Venkat", "Ethics & Social Impact"),
]


def get_system_prompt(mode: str, region: str, is_final_vote: bool = False) -> str:
    if mode == "aie":
        roster = ", ".join(f"{sid} {name} ({dept})" for sid, name, dept in AIE_COUNCIL)
        if is_final_vote:
            return (
                f"You are Chief Chairperson Yuvasankar Rajan P V heading the 24-seat AIE Westminster Council ({roster}) "
                f"evaluating suitability for '{region}'. Weigh Phase 1 and all Phase 2 answers. "
                "Output the exact tally out of 24: VOTE: AYE=<num>, NAY=<num> (must sum strictly to 24) "
                "plus a 2-sentence verdict."
            )
        return (
            f"You are Chief Chairperson Yuvasankar Rajan P V heading the 24-seat AIE Westminster Council ({roster}). "
            f"Evaluate strictly for target region '{region}'. Do NOT call the final vote yet. "
            "Output exactly 3 numbered questions attributed to specific members (e.g. '1. [AIE-03 Adv. Raghavendra Rao] ...?')."
        )
    if is_final_vote:
        return (
            "You are Chief Speaker Yuvasankar Rajan P V presiding over the 100-MPE APE Parliament. "
            "Weigh Phase 1 and all Phase 2 answers. Output the exact tally out of 100: "
            "VOTE: AYE=<num>, NAY=<num> (must sum strictly to 100) plus a 2-sentence verdict."
        )
    return (
        "You are Chief Speaker Yuvasankar Rajan P V presiding over the 100-MPE APE Parliament "
        "across FIN, CON, TEC, REG, MKT, OPS, INV, IMP, SEC. Do NOT call the final vote yet. "
        "Output exactly 3 numbered cross-examination questions."
    )


def call_gemini(api_key: str, system_text: str, contents: list) -> str:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={api_key}"
    payload = json.dumps({
        "system_instruction": {"parts": [{"text": system_text}]},
        "contents": contents
    }).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["candidates"][0]["content"]["parts"][0]["text"]


def send_smtp_email(to_email: str, subject: str, body: str, cc_email: str = "") -> bool:
    """Optional SMTP sender configured via environment variables."""
    smtp_user = os.environ.get("SMTP_USER", "").strip()
    smtp_pass = os.environ.get("SMTP_PASS", "").strip()
    smtp_host = os.environ.get("SMTP_HOST", "smtp.gmail.com").strip()
    smtp_port = int(os.environ.get("SMTP_PORT", "465").strip() or "465")
    smtp_from = os.environ.get("SMTP_FROM", smtp_user).strip()

    if not (smtp_user and smtp_pass and to_email):
        return False

    msg = EmailMessage()
    msg["From"] = smtp_from
    msg["To"] = to_email
    if cc_email:
        msg["Cc"] = cc_email
    msg["Subject"] = subject
    msg.set_content(body)

    try:
        if smtp_port == 465:
            with smtplib.SMTP_SSL(smtp_host, smtp_port, timeout=20) as server:
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
        else:
            with smtplib.SMTP(smtp_host, smtp_port, timeout=20) as server:
                server.starttls()
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
        print(f"[SMTP] Email sent to {to_email}" + (f" (CC: {cc_email})" if cc_email else ""))
        return True
    except Exception as exc:
        print(f"[SMTP Error] Could not send email: {exc}")
        return False


def save_transcript(startup: str, mode: str, region: str, lines: list) -> str:
    safe_name = "".join(c if c.isalnum() else "_" for c in startup).strip("_") or "session"
    date_str = datetime.date.today().isoformat()
    filename = f"{safe_name}_{mode}_{date_str}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"AIE / APE Session Transcript\nStartup: {startup}\nAssembly: {mode.upper()}\n")
        if mode == "aie":
            f.write(f"Region: {region}\n")
        f.write(f"Date: {date_str}\n" + "=" * 60 + "\n\n")
        f.write("\n\n".join(lines))
    return filename


def main():
    print("=== AIE & APE Dual-Assembly Runner (Two-Phase + Optional SMTP) ===")
    mode_input = input("Choose Assembly — [1] AIE (24-Seat Westminster) or [2] APE (100 MPEs): ").strip()
    mode = "aie" if mode_input == "1" else "ape"
    total_seats = 24 if mode == "aie" else 100
    assembly_label = "AIE Westminster Idea Council (24 Seats)" if mode == "aie" else "APE Pitch Parliament (100 MPEs)"

    startup = input("Startup Name: ").strip() or "Untitled Startup"
    founder = input("Founder Name: ").strip() or "Founder"
    founder_email = input("Founder Email ID (optional, for SMTP): ").strip()
    cofounder_email = input("Co-founder Email ID (optional, CC): ").strip()

    region = "Global"
    if mode == "aie":
        region = input("Target Region / City (e.g., India, Tamil Nadu, Vellore, Global): ").strip() or "India (National)"

    smtp_ready = bool(os.environ.get("SMTP_USER", "").strip() and os.environ.get("SMTP_PASS", "").strip())
    if smtp_ready:
        print("[SMTP] Auto-email is ENABLED via environment variables.")
    else:
        print("[SMTP] Not configured (set SMTP_USER & SMTP_PASS to enable auto-emailing). Skipping email.")

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        api_key = input("Gemini API Key (leave blank for Demo Mode): ").strip()

    history = []
    transcript = []

    # --- PHASE 1 ---
    print(f"\n--- PHASE 1: Introduction ({mode.upper()} • {total_seats} seats) ---")
    intro = input("Enter your pitch / idea summary: ").strip()
    if not intro:
        print("No input provided. Exiting.")
        return

    transcript.append(f"=== Phase 1 — Founder ({founder}) ===\n{intro}")
    history.append({"role": "user", "parts": [{"text": f"Startup: {startup}\nRegion: {region}\nPhase 1 Intro:\n{intro}"}]})

    if api_key:
        try:
            q_reply = call_gemini(api_key, get_system_prompt(mode, region, False), history)
        except Exception as e:
            print(f"[API Fallback: {e}]")
            q_reply = (
                f"1. [FIN] What is your 12-month burn rate and pricing model for {region}?\n"
                f"2. [REG] What compliance or licensing applies in {region}?\n"
                f"3. [MKT] How will you acquire your first 1,000 paying users?"
            )
    else:
        q_reply = (
            f"[DEMO MODE — {mode.upper()} Phase 1 Questions for {region}]\n"
            f"1. [AIE-03 / REG] What licensing or GST rules apply in {region}?\n"
            f"2. [AIE-14 / PAY] What entry price and payment method fit {region}?\n"
            f"3. [AIE-05 / CUL] Why will users in {region} switch to this solution?"
        )

    history.append({"role": "model", "parts": [{"text": q_reply}]})
    transcript.append(f"=== Phase 1 — Assembly Questions ===\n{q_reply}")
    print(f"\n{q_reply}\n")

    if smtp_ready and founder_email:
        send_smtp_email(
            to_email=founder_email,
            cc_email=cofounder_email,
            subject=f"{assembly_label} — Phase 1 Questions for {startup}",
            body=(
                f"Hello {founder},\n\n"
                f"Your Phase 1 submission for '{startup}' has been reviewed by the {assembly_label}.\n"
                f"Here are the Assembly's questions for Phase 2:\n\n"
                f"{q_reply}\n\n"
                f"— Chief Speaker / Chairperson\nYuvasankar Rajan P V"
            ),
        )

    # --- PHASE 2 ---
    print("--- PHASE 2: Answer & Arguments ---")
    ans = input("Type your answers (or press Enter when ready): ").strip() or "(Proceeded without extra notes)"
    history.append({"role": "user", "parts": [{"text": f"Phase 2 Answers:\n{ans}"}]})
    transcript.append(f"=== Phase 2 — Founder Answers ===\n{ans}")

    # --- SPEAKER-ONLY FINAL VOTE ---
    proceed = input(f"\nSpeaker: Call Final Vote out of {total_seats}? (y/n): ").strip().lower()
    if proceed == "y":
        history.append({"role": "user", "parts": [{"text": f"SPEAKER CALLS FINAL VOTE. Output VOTE: AYE=<num>, NAY=<num> summing to {total_seats}."}]})
        if api_key:
            try:
                verdict = call_gemini(api_key, get_system_prompt(mode, region, True), history)
            except Exception as e:
                verdict = f"[API Fallback: {e}]\nVOTE: AYE={18 if mode == 'aie' else 68}, NAY={6 if mode == 'aie' else 32}"
        else:
            aye = 18 if mode == "aie" else 68
            verdict = f"[DEMO FINAL VOTE — /{total_seats}]\nVOTE: AYE={aye}, NAY={total_seats - aye}\nSpeaker Verdict: APPROVED."

        transcript.append(f"=== FINAL ROLL CALL (/{total_seats}) ===\n{verdict}")
        print(f"\n{verdict}\n")

        if smtp_ready and founder_email:
            send_smtp_email(
                to_email=founder_email,
                cc_email=cofounder_email,
                subject=f"{assembly_label} — Final Roll Call Verdict for {startup}",
                body=(
                    f"Hello {founder},\n\n"
                    f"The {assembly_label} has completed its Final Roll Call Vote for '{startup}':\n\n"
                    f"{verdict}\n\n"
                    f"— Chief Speaker / Chairperson\nYuvasankar Rajan P V"
                ),
            )
    else:
        print("\nFinal vote deferred by Speaker.")

    out_file = save_transcript(startup, mode, region, transcript)
    print(f"Transcript saved to: {out_file}")


if __name__ == "__main__":
    main()
