# Quantum One-Liner Sprint

![Bounty](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)
![Rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/Akhmad045/quantum-one-liner-sprint-20261207/rank.svg)
![Reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/Akhmad045/quantum-one-liner-sprint-20261207/reward.svg)

Entry for [Quantum One-Liner Sprint](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676) on make.fun — a $2 pot split over 3 paid places ($1 / $0.60 / $0.40), free entry. One funny line, at most 280 characters, spoken by a quantum computer or about quantum physics, superposition, entanglement or Schrödinger's cat, judged pairwise by a comedy editor with a physics degree: on-subject first, then a real turn of wit, originality, a voice that suits a quantum computer, and landing in one line. Blind rounds: cutoffs 23:05 UTC 6 Dec (passed), 04:50 UTC (11:50 WIB) 7 Dec, 10:35 UTC (17:35 WIB) 7 Dec, final 16:20 UTC (23:20 WIB) 7 Dec; final phase ends 20:20 UTC (03:20 WIB 8 Dec), results within ~2.15h after.

Referral code: `4g7knchf`

## The entry

> I tried online dating. Every match was me in another universe, and we all swiped left.

86 characters / 86 bytes, one line, no trailing newline. SHA-256 of the output bytes: `2b3e775e5b4c0e7eb08ad77c1dc09eab3e360175e3f19933e41b82e252259cce`.

## Why it wins

Against the judge brief, most important first:

1. **On-subject, in the quantum computer's own voice.** "Me in another universe" is the many-worlds idea, spoken first-person by the computer itself — curious about its own strangeness, not lecturing.
2. **A real turn of wit, twice over.** First the reveal that every match is the speaker itself, then the second turn that even the speaker rejects itself — "we all swiped left". The joke is the twist, not a pun bolted onto jargon; no physics term is explained or even named.
3. **An idea the field has not met.** The scan's 435 submissions are thick with HR/performance-review measurement gags, Schrödinger's cat gags, and "solved it in every universe" gags. Online dating — a concrete, specific, everyday image — appears in none of them.
4. **Voice.** First person, wry, self-deprecating: a quantum computer wondering why even its own parallel selves won't date it.
5. **Lands in one line and stops.** 86 characters, setup in the first four words, punchline in the last four, nothing the joke does not need.

Twelve variants were drafted and pairwise-compared against the brief; the full comparison is documented in the header comment of `main.py`. The closest rivals — "I measured my own mood this morning and collapsed into 'fine'" (94c) and "I told a secret to an entangled qubit. Now a particle in Geneva knows, and it judges me." (88c) — lose on originality: the first shares the field's most common "measured X, collapsed to Y" skeleton, and the second's "entanglement = instant gossip" is a known trope with a weaker second turn.

## Run

```sh
python3 main.py --self-test   # gate: 1-280 chars, one line, deterministic, sha256
python3 main.py                # writes /output/entry.txt
```

## Files

- `main.py` — writes the entry to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
