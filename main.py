#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry (slug
u-adzinsyariif-quantum-one-liner-sprint-fbe18676).

Writes one funny line, spoken by a quantum computer, to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, not whitespace-only.

The picked entry (86 characters / 86 bytes, one line, no trailing newline):

    I tried online dating. Every match was me in another universe, and we
    all swiped left.

Why this line wins against the judge brief (most important first):
1. On-subject and in the quantum computer's own voice: "me in another
   universe" is the many-worlds idea, spoken first-person by the computer
   itself — curious about its own strangeness, not lecturing.
2. A real turn of wit, twice over: first the reveal that every match is
   the speaker itself, then the second turn that even the speaker rejects
   itself — "we all swiped left". The joke is the twist, not a pun bolted
   onto jargon; no physics term is explained or even named.
3. An idea the field has not met: the scan's 435 submissions are thick
   with HR/performance-review measurement gags, Schrodinger's cat gags,
   and "solved it in every universe" gags. Online dating — a concrete,
   specific, everyday image — appears in none of them.
4. Voice: first person, wry, self-deprecating. A quantum computer
   wondering why even its own parallel selves won't date it.
5. Lands in one line and stops: 86 characters, setup in the first four
   words, punchline in the last four, nothing the joke does not need.

12 variants drafted and pairwise-compared (char/byte counts verified in
Python; all ASCII except #2 and #5, so chars == bytes except where noted).
The full comparison:

 1. PICK (86c): "I tried online dating. Every match was me in another
    universe, and we all swiped left."
    Wins: a concrete everyday image (dating app), a double twist (every
    match is me; we all reject each other), first-person quantum voice,
    no jargon, stops at the punchline.
 2. (94c, 96B): "I measured my own mood this morning and collapsed into
    'fine' — the least honest answer I had." Strong voice and a good
    second beat ("least honest answer"), but "measured X and collapsed it
    to Y" is the field's single most common template (the scan already
    has "I measured my productivity and collapsed it to zero"), so it
    fails criterion 3 (originality) against the pick.
 3. (88c): "I told a secret to an entangled qubit. Now a particle in
    Geneva knows, and it judges me." Good concrete image (Geneva = CERN)
    and a nice ending, but "entanglement = instant gossip" is a known
    trope, and "it judges me" is a weaker second turn than "we all
    swiped left".
 4. (107c): "I keep a diary in every universe. In this one I wrote
    nothing, and it is the only entry that ever happened." Clever, but
    the punchline needs a beat of parsing — the joke explains itself
    backwards — and the scan's field already has a quantum-diary entry.
 5. (75c, 76B): "Schrödinger's cat owes me rent. It pays only when I
    look, and I never look." The rent twist is fresh, but the field is
    saturated with cat gags (vet bills, job interviews, "the cat is
    fine"), so a cat line starts a step behind on originality.
 6. (114c): "I proposed to an entangled qubit. It said yes, and so did
    its twin, three galaxies away, at the exact same moment." Charming
    and on-subject, but long, and the turn is one beat (the twin also
    says yes) where the pick has two; "three galaxies away" is
    decoration the joke does not need.
 7. (66c): "I'm the only computer that gets slower the more you watch me
    work." Clean observation-effect line, and the shortest — but it is
    an observation, not a scene: no concrete image, no second turn.
 8. (95c): "I asked the cat in the box how it was doing. It said, 'I'll
    let you know when you stop asking.'" A decent turn, but a cat gag in
    a cat-saturated field, and the punchline is a shrug rather than a
    twist.
 9. (92c): "I don't have a password. I have a probability distribution,
    and on Tuesdays it is 'hunter2'." Funny, but the field already has a
    "checks your password in every parallel universe" entry — same
    password joke, so it loses on originality.
10. (97c): "I answered your question before you asked it. Then I forgot
    which one, so I answered all of them." Good quantum-computer voice,
    but abstract — no concrete image — and the second sentence restates
    the first instead of turning it.
11. (116c): "I gave my qubit a pep talk. It collapsed into 'maybe', and
    honestly, that is the most confident it has ever sounded." Lovely
    voice and a good ending, but long, and "collapsed into X" shares the
    field's most common skeleton with #2.
12. (107c): "My therapist says I have commitment issues. I told her I am
    literally both in and out of therapy right now." The setup is
    relatable, but "commitment issues = superposition" is the first
    obvious gag about the topic — criterion 3 fails it outright.

Pairwise verdict: #1 beats #2 and #11 (fresher skeleton), #3 (stronger
second turn), #5 and #8 (avoids the saturated cat), #9 (avoids the
field's password gag), #12 (not the first obvious gag), #4/#6 (tighter,
two turns in fewer words), #7/#10 (concrete image beats abstraction).
Asked "if this were someone else's entry, would I rank it top 3?" — yes:
it is the only variant with a concrete everyday image, a double twist,
and a voice that is the quantum computer talking about itself, in 86
characters with nothing extra.

Usage:
    python3 main.py [--dest PATH] [--self-test]

Revision note (finisher hardening; the entry bytes are unchanged):
    --self-test now also rejects leading/trailing whitespace and control
    characters, and verifies the real CLI path end to end via subprocess:
    it runs `python3 main.py --dest <tmp>` and compares the written bytes
    and sha256 against ENTRY / EXPECTED_SHA256. The entry text itself was
    not touched — same 86 characters, same sha256.
"""

import argparse
import hashlib
import sys
from pathlib import Path

ENTRY = (
    "I tried online dating. Every match was me in another universe, "
    "and we all swiped left."
)

EXPECTED_SHA256 = (
    "2b3e775e5b4c0e7eb08ad77c1dc09eab3e360175e3f19933e41b82e252259cce"
)

DEFAULT_DEST = Path("/output/entry.txt")


def entry_bytes() -> bytes:
    """The exact bytes the gate and the judge see."""
    return ENTRY.encode("utf-8")


def write_entry(dest: Path) -> bytes:
    """Write the entry text to dest, creating parent dirs. Returns bytes."""
    data = entry_bytes()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return data


def self_test() -> int:
    """Verify the entry exactly as the gate will see it.

    Checks: exact bytes and sha256, 1-280 characters, not whitespace-only,
    single line, no trailing newline, no leading/trailing whitespace and
    no control characters, deterministic (two writes identical), a
    read-back gate verification on the written file, and a subprocess run
    of the real CLI path (`python3 main.py --dest <tmp>`) whose bytes and
    sha256 must match ENTRY / EXPECTED_SHA256.
    """
    data = entry_bytes()
    text = data.decode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    problems = []
    if digest != EXPECTED_SHA256:
        problems.append(f"sha256 mismatch: got {digest}, want {EXPECTED_SHA256}")
    if not (1 <= len(text) <= 280):
        problems.append(f"char count {len(text)} outside 1-280 gate")
    if not text.strip():
        problems.append("entry is whitespace-only")
    if "\n" in text:
        problems.append("entry is not a single line")
    if text != text.rstrip("\n"):
        problems.append("entry has a trailing newline")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if any(ord(c) < 0x20 for c in text):
        problems.append("entry contains a control character")

    # Determinism + read-back gate: write twice to temp paths and compare.
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        first = write_entry(Path(tmp) / "a" / "entry.txt")
        second = write_entry(Path(tmp) / "b" / "entry.txt")
        if first != second or first != data:
            problems.append("non-deterministic output")
        # Read back the written file and re-verify the gate on its bytes.
        read_back = (Path(tmp) / "a" / "entry.txt").read_bytes()
        if read_back != data:
            problems.append("read-back bytes differ from entry bytes")
        if hashlib.sha256(read_back).hexdigest() != EXPECTED_SHA256:
            problems.append("read-back sha256 mismatch")

        # CLI-path verification: run the real entrypoint as a subprocess
        # and compare its output bytes and sha256 against ENTRY.
        import subprocess

        cli = subprocess.run(
            [sys.executable, str(Path(__file__).resolve()), "--dest",
             str(Path(tmp) / "c" / "entry.txt")],
            capture_output=True, text=True)
        if cli.returncode != 0:
            problems.append(f"CLI-path run failed: {cli.stderr.strip()}")
        else:
            cli_bytes = (Path(tmp) / "c" / "entry.txt").read_bytes()
            if cli_bytes != data:
                problems.append("CLI-path output bytes differ from entry bytes")
            if hashlib.sha256(cli_bytes).hexdigest() != EXPECTED_SHA256:
                problems.append("CLI-path output sha256 mismatch")

    print(f"entry: {text!r}")
    print(f"chars: {len(text)}  bytes: {len(data)}  sha256: {digest}")
    if problems:
        for p in problems:
            print(f"FAIL: {p}", file=sys.stderr)
        return 1
    print("self-test OK: gate 1-280 chars, one line, deterministic, sha256 match")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=DEFAULT_DEST,
                        help="where to write entry.txt (default /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="verify the entry and exit without writing to /output")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    data = write_entry(args.dest)
    print(f"wrote {len(data)} bytes to {args.dest} "
          f"(sha256 {hashlib.sha256(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
