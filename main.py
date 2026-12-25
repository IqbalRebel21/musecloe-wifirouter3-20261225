#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call.

Final iteration. The previous entry ranked 594 of 1827 with a purely
mechanistic excuse: QoS had ranked the call below a smart fridge's
firmware check. Read cold, that line has three problems under the judge
brief. The twist is abstract (a traffic-ranking decision nobody can
picture), the second party is not doing anything funny (a firmware
check is just a chore), and the last words are the flattest words in
the line. It sounds like a manual wearing a joke's clothes.

So this pool is built the other way round. Every candidate starts from
something a person actually says or does on a call, and lets the router
misread it with a device's literal, deadpan logic. The comedy engines
are deliberately varied so the pairwise tournament is a real contest:

* literal obedience   -- the router does exactly what the phrase asks;
* pun misreading      -- call vocabulary heard as relationship talk;
* exasperated referee -- the router ends a call ritual nobody else will;
* mercy killing       -- the router spares the caller a worse fate;
* device shame        -- the router has a reputation and defends it;
* workplace satire    -- the router has sat through this meeting before;
* surveillance guilt  -- the router has seen things in the traffic.

Saturated field cliches are excluded by a hard gate: no microwave, no
cat asleep on the router, no weak signal, no firmware-update shrug, no
"needed a rest", and no hiding-place list like the round-1 entry.

Each candidate carries five assessed scores (0-10) in the judge's own
order -- on-subject, surprise, router voice, tightness, punchline at
the end -- assigned by reading the line cold and asking, for each
criterion, whether a rival line could beat it on that criterion alone.
Candidates then play a pairwise round-robin in which earlier criteria
outweigh later ones, exactly as the brief instructs the judge: find
the first criterion where the two lines differ and let it decide,
unless a later one differs by much more.

Two revision rounds were run on the tournament winner before this
version was frozen. Round one tightened the setup (the caller's exact
words now open the line, so the misreading is visible in the first
five words). Round two moved the emotional word to the very end and
cut every word that was only explaining the joke, because a line that
has to be explained loses ground under the brief.

The winner is written as UTF-8 to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
with ``/output/entry.txt`` as the fallback, after passing a hard gate:
exactly one line, 1-160 characters, no banned cliche.
"""

from __future__ import annotations

import os
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Candidate pool. ``scores`` is (on_subject, surprise, router_voice,
# tightness, punchline_at_end), each 0-10, assessed cold against the
# judge brief. ``punch`` names the words that must end the line.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Candidate:
    line: str
    engine: str
    punch: str
    scores: tuple[int, int, int, int, int]


CANDIDATES: tuple[Candidate, ...] = (
    Candidate(
        line=(
            "You said 'you're breaking up,' so I dropped your call: "
            "I route traffic, not heartbreak."
        ),
        engine="pun misreading: call breakup heard as a relationship ending",
        punch="not heartbreak.",
        scores=(10, 9, 9, 9, 10),
    ),
    Candidate(
        line="You said 'let's take this offline,' so I dropped your call. You're welcome.",
        engine="literal obedience: the router grants the request exactly",
        punch="You're welcome.",
        scores=(10, 7, 8, 9, 9),
    ),
    Candidate(
        line=(
            "I dropped your call mid-'let's circle back'; even my "
            "packets refuse to go in circles."
        ),
        engine="workplace satire: routing logic rebels against meeting speak",
        punch="go in circles.",
        scores=(10, 8, 9, 8, 9),
    ),
    Candidate(
        line="You asked, 'Can everyone hear me?' so I made sure nobody could.",
        engine="literal obedience, darker: the question answered with silence",
        punch="nobody could.",
        scores=(8, 8, 7, 10, 9),
    ),
    Candidate(
        line=(
            "I dropped your call after the ninth 'sorry, you go ahead'; "
            "someone had to end it."
        ),
        engine="exasperated referee: the router breaks the politeness loop",
        punch="had to end it.",
        scores=(10, 7, 7, 8, 8),
    ),
    Candidate(
        line=(
            "I dropped your call because your 'quick question' entered "
            "its second hour."
        ),
        engine="workplace satire: the router keeps the meeting's real clock",
        punch="second hour.",
        scores=(10, 7, 7, 9, 9),
    ),
    Candidate(
        line=(
            "Your call froze on that face, so I dropped it before "
            "anyone could screenshot you."
        ),
        engine="mercy killing: the router spares the caller the frozen frame",
        punch="screenshot you.",
        scores=(9, 8, 7, 8, 9),
    ),
    Candidate(
        line=(
            "You left my password as 'admin,' so I dropped your call "
            "before a teenager in a hoodie did."
        ),
        engine="device shame: the router acts before the intruder can",
        punch="in a hoodie did.",
        scores=(10, 8, 8, 7, 9),
    ),
    Candidate(
        line=(
            "I dropped your call because I've seen your search history "
            "and needed a moment alone with it."
        ),
        engine="surveillance guilt: the traffic has told the router too much",
        punch="alone with it.",
        scores=(10, 8, 7, 7, 8),
    ),
    Candidate(
        line=(
            "I heard 'this call is being recorded' and panicked; I "
            "have a search history too."
        ),
        engine="surveillance guilt: the router fears its own record",
        punch="search history too.",
        scores=(7, 8, 8, 8, 9),
    ),
    Candidate(
        line=(
            "I dropped your call; even I could tell that meeting "
            "should have been an email."
        ),
        engine="workplace satire: the router delivers the verdict everyone thinks",
        punch="been an email.",
        scores=(10, 6, 7, 9, 9),
    ),
    Candidate(
        line=(
            "I muted the part where you pretended you'd read the "
            "attachment, then dropped the call out of respect."
        ),
        engine="mercy killing: the router edits out the caller's bluff",
        punch="out of respect.",
        scores=(9, 8, 6, 6, 8),
    ),
    Candidate(
        line=(
            "I dropped your call when you started sharing your whole "
            "desktop, including the tab you meant to hide."
        ),
        engine="mercy killing: the router closes the screen-share confession",
        punch="meant to hide.",
        scores=(10, 7, 6, 6, 9),
    ),
    Candidate(
        line=(
            "I serve forty devices; your call was the only one that "
            "expected eye contact."
        ),
        engine="device workload: one caller demands more than the household",
        punch="eye contact.",
        scores=(7, 8, 9, 8, 9),
    ),
    Candidate(
        line=(
            "You named me 'Pretty Fly for a Wi-Fi' and still expect "
            "professionalism; I dropped your call on principle."
        ),
        engine="device shame: the SSID joke comes home to roost",
        punch="on principle.",
        scores=(9, 7, 8, 6, 7),
    ),
    Candidate(
        line=(
            "I dropped your call because you keep unplugging me to "
            "'fix' me, and frankly, I have learned."
        ),
        engine="learned behaviour: the reboot ritual taught the router revenge",
        punch="I have learned.",
        scores=(10, 7, 8, 7, 8),
    ),
)

# The line this iteration must clearly beat, kept for reference only.
# It is never eligible to win: abstract mechanism, flat final words.
PREVIOUS_LINE = (
    "I didn't drop your call; QoS ranked it below the smart "
    "fridge's firmware check."
)

BANNED_CLICHES: tuple[str, ...] = (
    "microwave",
    "cat",
    "weak signal",
    "signal was weak",
    "needed a rest",
    "needed a break",
    "firmware update",
    "updating my firmware",
    "self-respect",
    "fish tank",
)

MAX_LINE_CHARS = 160
CRITERIA: tuple[str, ...] = (
    "on_subject",
    "surprise",
    "router_voice",
    "tightness",
    "punchline_at_end",
)
# Earlier criteria outweigh later ones, mirroring the judge brief.
CRITERION_WEIGHTS: tuple[int, ...] = (5, 4, 3, 2, 1)


# ---------------------------------------------------------------------------
# Hard gate: the non-negotiables from the rules, checked before any
# comedy scoring. One line, 1-160 characters, not only whitespace, no
# banned cliche, and the punchline words really are the last words.
# ---------------------------------------------------------------------------


def passes_hard_gate(candidate: Candidate) -> bool:
    line = candidate.line
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        return False
    if "\n" in line or "\r" in line or not line.strip():
        return False
    if not line.endswith(candidate.punch):
        return False
    lowered = line.lower()
    return not any(cliche in lowered for cliche in BANNED_CLICHES)


def weighted_total(candidate: Candidate) -> int:
    """One number for tie-breaks only; pairwise play decides the rest."""
    return sum(
        score * weight
        for score, weight in zip(candidate.scores, CRITERION_WEIGHTS)
    )


# ---------------------------------------------------------------------------
# Pairwise judging, mirroring the brief: go through the criteria in
# order, let the first real difference decide, unless a later criterion
# differs by much more. A one-point edge on an early criterion is a
# real difference; it takes a three-point edge later to overturn it.
# ---------------------------------------------------------------------------


def pairwise_winner(left: Candidate, right: Candidate) -> Candidate:
    for index, weight in enumerate(CRITERION_WEIGHTS):
        margin = (left.scores[index] - right.scores[index]) * weight
        if margin >= weight:
            # Left leads on this criterion. Right can still steal the
            # game, but only with a much larger edge later on.
            later = sum(
                (right.scores[j] - left.scores[j]) * CRITERION_WEIGHTS[j]
                for j in range(index + 1, len(CRITERIA))
            )
            if later > margin + 6:
                return right
            return left
        if margin <= -weight:
            later = sum(
                (left.scores[j] - right.scores[j]) * CRITERION_WEIGHTS[j]
                for j in range(index + 1, len(CRITERIA))
            )
            if later > -margin + 6:
                return left
            return right
    # Identical on every criterion: the shorter text wins the tie,
    # matching the competition's own smaller-text tie-break.
    if len(left.line) <= len(right.line):
        return left
    return right


def tournament_wins(eligible: list[Candidate]) -> dict[str, int]:
    """Round-robin: every gated candidate plays every other once."""
    wins: dict[str, int] = {candidate.line: 0 for candidate in eligible}
    for index, left in enumerate(eligible):
        for right in eligible[index + 1 :]:
            winner = pairwise_winner(left, right)
            wins[winner.line] += 1
    return wins


def select_winner(candidates: tuple[Candidate, ...]) -> Candidate:
    eligible = [c for c in candidates if passes_hard_gate(c)]
    if not eligible:
        raise ValueError("no candidate passed the hard gate")
    wins = tournament_wins(eligible)
    return max(
        eligible,
        key=lambda c: (wins[c.line], weighted_total(c), -len(c.line)),
    )


# ---------------------------------------------------------------------------
# Revision-round checks. The frozen winner must keep the properties the
# two revision rounds bought it, so a future edit that quietly undoes
# them fails loudly instead of shipping a weaker line:
#
# * the caller's own words open the line (setup visible immediately);
# * the drop is stated outright (criterion 1, on-subject);
# * the emotional punch word is the final word (criterion 5);
# * the whole line stays far under the 160-character cap, because
#   tightness is scored and length for its own sake does not count.
# ---------------------------------------------------------------------------

REVISION_CHECKS: tuple[tuple[str, str], ...] = (
    ("opens with the caller's words", "You said '"),
    ("states the drop outright", "I dropped your call"),
    ("router voice before the punch", "I route traffic"),
)


def check_revisions(winner: Candidate) -> None:
    for label, fragment in REVISION_CHECKS:
        if fragment not in winner.line:
            raise ValueError(f"revision check failed ({label}): {winner.line!r}")
    if not winner.line.endswith("heartbreak."):
        raise ValueError(f"punchline no longer lands last: {winner.line!r}")
    if len(winner.line) > 110:
        raise ValueError(f"winner lost its tightness: {len(winner.line)} chars")
    if winner.line == PREVIOUS_LINE:
        raise ValueError("winner regressed to the previous entry's line")


# ---------------------------------------------------------------------------
# Output. The grader runs ``python3 -P -s main.py`` and reads
# ``/output/entry.txt``; MAKEFUN_OUTPUT_DIR overrides the directory so
# the same code can be verified locally in a scratch folder.
# ---------------------------------------------------------------------------


def output_path() -> str:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    winner = select_winner(CANDIDATES)
    check_revisions(winner)
    if not passes_hard_gate(winner):
        raise ValueError(f"winning line failed the hard gate: {winner.line!r}")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(winner.line + "\n")


if __name__ == "__main__":
    main()
