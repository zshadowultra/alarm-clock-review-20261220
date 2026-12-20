from pathlib import Path

ENTRY = "5 stars. My clock's 6:30 siren got me out of bed; its nine-minute snooze got me out of a job."

assert 1 <= len(ENTRY) <= 140

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")
