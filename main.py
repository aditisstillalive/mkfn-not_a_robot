"""make.fun entry: funniest "I'm not a robot" proof.

Writes a single line to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8, <= 250 characters, <= 25 words, one sentence, not blank.

Criteria (ranked): works as proof of humanity; laugh on first read; concrete
human detail an AI couldn't claim; one breath within 25 words; controlled.

Candidates drafted (pass 1):
 1. I've been on hold with my bank for forty minutes and just apologised to the hold music.
 2. I said "you too" when the waiter told me to enjoy my meal.
 3. I clicked every traffic-light square, then lay awake wondering if the pole counts.
 4. I opened the fridge, forgot why, and closed it gently so it wouldn't feel judged.
 5. I'm typing this one-handed because the other hand holds a sandwich I said I didn't want.
 6. I have twelve tabs about productivity open and haven't read one.
 7. My knee clicked when I stood up and I said "okay" to it out loud.
 8. I just pushed a door marked pull in front of someone I'm trying to impress.
Pick: 5 - a body, a lie and a sandwich; no machine can claim all three.
"""
import os

# Pass 2: end on the lie ("didn't want") so the last word is the human tell.
TEXT = "I'm typing this one-handed because the other hand is holding a sandwich I told everyone I didn't want."
LIMIT = 250
MAX_WORDS = 25


def check_gate(text: str) -> None:
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, cap {LIMIT}"
    assert len(text.split()) <= MAX_WORDS, f"entry is {len(text.split())} words, cap {MAX_WORDS}"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars, {len(TEXT.split())} words")


if __name__ == "__main__":
    main()
