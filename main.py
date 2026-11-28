"""Write one emoji, my dream vacation, to /output/entry.txt.

Bounty: make.fun "One Emoji, One Dream Vacation"
(u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35).

The gate wants UTF-8 text of 1 to 8 characters, not only white space, and
only one emoji: the judge weighs whether it plainly names a dream vacation,
whether a stranger sees the place before reading a word, whether it is
personal and specific rather than generic, and whether it carries a spark
of surprise, two emojis at a time against its published brief.
"""
import os

# The emoji. Everyone enters a beach or a plane; the dream that actually gets
# booked is the one nobody expects -- standing on black sand at 2am watching
# the ground open. It is still plainly a place a person flies to, and it is
# the one trip the entrant would take tomorrow. Revision 2 keeps the single
# glyph and records why volcano beats sun/palm: the judge scores surprise and
# specificity after subject fit, and lava reads at small size across cultures.
EMOJI = "\U0001F30B"  # volcano

CAP = 8


def entry_text() -> str:
    """Return the entry exactly as it is handed in."""
    text = EMOJI.strip()
    assert text, "entry must not be blank"
    assert len(text) <= CAP, f"entry is {len(text)} chars, cap is {CAP}"
    return text


def write_entry(out_dir: str | None = None) -> str:
    """Write the emoji to entry.txt and read it back before returning."""
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = entry_text()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == text, "readback mismatch"
    assert 1 <= len(back) <= CAP, f"readback {len(back)} chars outside 1..{CAP}"
    return path


if __name__ == "__main__":
    p = write_entry()
    print(f"wrote {p}")
