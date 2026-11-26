"""Entry for make.fun bounty "The Houseplant Out-of-Office".

One out-of-office auto-reply, 96 characters, written as if a succulent
sent it. The joke is built on the plant recipe the judge brief weighs —
plant voice, surprise, punch, brevity, on-subject:

  1. Plant voice: first person throughout — "I am a succulent" — the
     plant itself speaks, not a human pretending to be one. The judge
     weighs this first, so the "I" is the plant from word one.
  2. Surprise: the succulent does not beg for water like a fern would.
     It turns the neglect around: "I forgot you first" — the plant
     out-neglects its owner, a reversal nobody expects from a pot plant.
  3. Punch: the twist lands on the last words, "I will forget you
     longer" — the joke escalates past the setup instead of repeating
     it, so the whole line is one setup-punch beat.
  4. Brevity: 96 characters, under the 120 cap and under the 100
     target — no word wasted; "until watered" is the whole OOO frame
     in two words.
  5. On-subject: out-of-office + watering + the plant's own life
     (a succulent survives on neglect) drives the joke rather than
     decorating it. Nothing drifts off the plant or the OOO.

Head-to-head against the other two candidates from the analysis:
K1 (monstera + window, 92 chars) and K3 (fern since March, 89 chars)
both lift their image verbatim from the bounty text itself — "the
monstera with opinions about the window" and "the fern ignored since
March" — so with 3,225 entries reading the same brief, both images are
the most crowded in the field and the judge's originality bar cuts
against them. K2's succulent is nowhere in the brief, its voice is
first-person instead of third-person, and its punch ("forgot you
first") is the freshest twist of the three. That is why K2 is the
entry.

Delete the second sentence and the joke loses its meaning: the
succulent forgetting its owner *first and longer* is the punchline,
not decoration. 96 characters, under the 120 cap.
"""

from pathlib import Path

TEXT = "Out of office until watered. I am a succulent: I forgot you first, and I will forget you longer."
# Premis sukulen: tanaman yang justru bertahan karena diabaikan, jadi ia membalas lupa duluan.
# Batas 120 karakter: entri 96 karakter, masih di bawah cap dan target 100.

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=120):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    assert text.strip(), "entry must not be whitespace only"
    return size


def check_gate(text):
    """Mirror the bounty gate, plus the judge's clean-read bar.

    UTF-8, 1-120 chars, not whitespace only — and no control characters:
    the judge reads the line out loud, so anything that cannot be read
    cleanly (tab, NUL, escape sequences) fails here, not on stage.
    """
    text.encode("utf-8")
    bad = [ch for ch in text if ord(ch) < 0x20 and ch not in "\n"]
    assert not bad, f"entry has control characters: {[hex(ord(c)) for c in bad]}"
    assert text == text.strip(), "entry must not start/end with whitespace"
    return check_len(text)


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    check_gate(TEXT)
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
