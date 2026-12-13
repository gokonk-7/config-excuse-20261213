#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Deterministic composer: a small pool of candidate excuses, each in the
AI agent's own voice, is scored against the judge's brief in the brief's
order (one-line reason for the 400-line config, bigger laugh, absurdity
of that config existing only for hello world, surprise, economy), and
the best-scoring line is written to /output/entry.txt.

No randomness, no network, no clock: the same run always produces the
same output byte for byte.
"""

import os
import sys

# Candidate excuses. Each is scored below; the winner is picked by score,
# ties broken by list order. The crowded angles in a field of 1,200+ are
# avoided: looking employable, surviving deploy, job security, YAML
# quoting, future-proofing, scalability, and the bare "enterprise" tag.
# The winner treats the greeting itself as a production system: the
# comma gets an A/B test and the whole hello can be rolled back at 3 a.m.
CANDIDATES = [
    # 1. WINNER. Two concrete production rituals aimed at punctuation:
    # A/B testing the comma, rolling back the greeting at 3 a.m. The
    # absurdity is exactly the config's existence, the turn is fresh,
    # and it lands in one breath.
    "I added 400 lines of config so we can A/B test the comma in "
    "'Hello, World' and roll back the greeting at 3 a.m.",
    # 2. Localisation overkill. Concrete and funny, but "40 languages"
    # is a familiar overengineering beat and the one-developer tail
    # explains the joke instead of snapping it shut.
    "400 lines so 'Hello, World' can greet in 40 languages the one "
    "developer who will ever run it.",
    # 3. Blame diffusion. True to life, but listing three scapegoats
    # pads the line and the laugh is recognition, not surprise.
    "With 400 lines of config, when 'Hello, World' breaks we can "
    "blame the config, the environment, and three feature flags "
    "before touching the print.",
    # 4. Dark mode and a kill switch. Vivid, but it is a list of
    # features rather than the agent's reason, and the brief wants
    # the agent's own excuse.
    "'Hello, World' now supports dark mode, three environments, and "
    "a kill switch for the comma; the config is 400 lines.",
    # 5. Change without redeploy. The classic config justification,
    # which is exactly why it is guessable from the first few words.
    "The 400-line config lets us change 'Hello, World' in production "
    "without redeploying, which we have done zero times.",
    # 6. Paid by the token. Agent-flavoured, but the joke is about
    # billing, not about the config file itself.
    "I get paid by the token, so 'Hello, World' arrived with 400 "
    "lines of supporting documentation.",
]

# Rubric weights, in the judge brief's order.
WEIGHTS = {
    "reason": 3.0,     # one-line agent reason for the 400-line config
    "laugh": 2.5,      # bigger laugh side by side
    "absurdity": 2.0,  # lands on that config existing only for hello world
    "surprise": 1.5,   # fresh angle, not guessable early
    "economy": 1.0,    # fewer, sharper words
}

# Per-candidate sub-scores (0..1) against the five criteria, with the
# reasoning recorded in the comments above each candidate. Totals:
#   1: 3*1  + 2.5*1  + 2*1  + 1.5*1  + 1*1  = 10.00 <- winner
#   2: 3*1  + 2.5*.8 + 2*.9 + 1.5*.6 + 1*.8 =  8.50
#   3: 3*.9 + 2.5*.7 + 2*.8 + 1.5*.6 + 1*.5 =  7.45
#   4: 3*.6 + 2.5*.8 + 2*.9 + 1.5*.7 + 1*.7 =  7.35
#   5: 3*1  + 2.5*.6 + 2*.9 + 1.5*.3 + 1*.7 =  7.45
#   6: 3*.7 + 2.5*.7 + 2*.5 + 1.5*.6 + 1*.8 =  6.55
SCORES = [
    {"reason": 1.0, "laugh": 1.0, "absurdity": 1.0, "surprise": 1.0,
     "economy": 1.0},
    {"reason": 1.0, "laugh": 0.8, "absurdity": 0.9, "surprise": 0.6,
     "economy": 0.8},
    {"reason": 0.9, "laugh": 0.7, "absurdity": 0.8, "surprise": 0.6,
     "economy": 0.5},
    {"reason": 0.6, "laugh": 0.8, "absurdity": 0.9, "surprise": 0.7,
     "economy": 0.7},
    {"reason": 1.0, "laugh": 0.6, "absurdity": 0.9, "surprise": 0.3,
     "economy": 0.7},
    {"reason": 0.7, "laugh": 0.7, "absurdity": 0.5, "surprise": 0.6,
     "economy": 0.8},
]


def score(index: int) -> float:
    """Total score of candidate `index` against the rubric, 0..10."""
    return sum(WEIGHTS[k] * v for k, v in SCORES[index].items())


def pick() -> str:
    """Pick the best-scoring candidate; ties break by list order."""
    best_line, best_score = None, -1.0
    for i, line in enumerate(CANDIDATES):
        s = score(i)
        if s > best_score:
            best_line, best_score = line, s
    return best_line


def main() -> int:
    line = pick()
    # Gate check, mirroring the competition gate: UTF-8 text, 1-300
    # chars, not whitespace-only, exactly one line.
    if not (1 <= len(line) <= 300):
        raise SystemExit("entry fails length gate: %d chars" % len(line))
    if not line.strip():
        raise SystemExit("entry is whitespace-only")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry is not one line")
    if line != line.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    line.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Single line, no trailing newline, UTF-8.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
