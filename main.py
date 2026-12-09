import os

ENTRY = (
    "Day 1-2: List 60 local plumbers and electricians from Google Maps "
    "and save their mobile numbers. Send each a short WhatsApp message "
    "with a one-line demo of the AI receptionist: it texts back every "
    "missed call within 30 seconds, asks what the job is, and books it "
    "into their calendar. It answers the calls they miss while out on a "
    "job, so no customer is lost. "
    "Day 3-4: Run a live 15-minute demo for the 12 who reply, using "
    "their own business name. Offer setup at $200 plus $50 a month, no "
    "contract. "
    "Day 5-7: Close 5 clients. Each pays $100 up front through a Stripe "
    "payment link before setup, and $100 when the agent goes live. "
    "Start-up cost is $0, using free WhatsApp Business and a free trial "
    "of the answering tool. "
    "Result: 5 clients x $200 = $1,000 in the first week, plus $250 a "
    "month recurring."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
