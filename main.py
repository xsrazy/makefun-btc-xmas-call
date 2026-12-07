"""Christmas Day Bitcoin Call entry for make.fun.

Bounty: u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e
("Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast", $2.10).

Market facts used (verified 7 Dec 2026, ~11:00 WIB):
- BTC near $47,000 (CoinGlass $47,169, +6.8% in 24h; Binance ~$46,945).
- Down 21% in 7 days and 48% year to date; weekend low $40,953, lowest
  since January 2024, then a +15% rebound in two days.
- Trigger (Reuters, 6 Dec): fear that AI advances could break current
  encryption, a narrative shock, NOT proof of damage to Bitcoin's
  cryptography.
- 24-hour range: $43,400-$47,495.

Judging criteria (from the competition kit, in order): (1) a clear price
call for Christmas Day 2026, (2) concrete checkable drivers with numbers
and dates, (3) coherent reasoning, (4) named assumptions and the events
that would prove the call wrong, (5) clear English. Criterion 4 is why
the final entry ends with an explicit falsification sentence. No ETF flow
figures are used because none were verified; ETF outflows are named only
as a falsifying event, without invented numbers.

Five candidate drafts, judged head to head on evidence, coherence,
English clarity, and call specificity:

Candidate A - cautious bounce (WINNER):
"Bitcoin trades near $47,000 after a brutal week: down 21% in seven
days and 48% year to date. It fell to $40,953 over the weekend, its
lowest since January 2024, then rebounded 15% in two days. The trigger
was fear that AI advances could break current encryption, a narrative
shock, not proof of harm to Bitcoin's cryptography. The 24-hour range
of $43,400-$47,495 shows buyers defending the lows, but the downtrend
is not yet broken. Christmas Day 2026 call: $46,000-$52,000, confidence
55%. Expect a choppy grind higher, not a straight recovery."

Candidate B - strong recovery:
"Bitcoin is staging a powerful recovery. After crashing to $40,953, its
lowest since January 2024, it surged 15% in two days to near $47,000
as the market realised the AI encryption scare was only a narrative.
With panic fading, momentum flips upward fast. Christmas Day 2026 call:
$52,000-$58,000, confidence 45%. The bottom is in and the year ends
with a strong rally."

Candidate C - continued decline:
"Bitcoin near $47,000 is a dead-cat bounce. It is down 21% in a week
and 48% this year, and the AI encryption fear has only just begun to
sink in. The weekend low of $40,953 will not hold once leveraged longs
unwind further. Christmas Day 2026 call: $36,000-$42,000, confidence
40%. Sell every rally into Christmas."

Candidate D - range-bound:
"Bitcoin is stuck. After falling 21% in a week to a $40,953 low, the
15% rebound to near $47,000 only restores the middle of the range. The
AI encryption scare is unproven but unresolved, so neither bulls nor
bears have a catalyst. Christmas Day 2026 call: $44,000-$49,000,
confidence 60%. Expect sideways chop into Christmas."

Candidate E - sharp rebound:
"The AI encryption scare is already priced in and wrong: nothing about
Bitcoin's cryptography has changed, so the 15% rebound from $40,953 is
just the start. Shorts are trapped and $47,000 is the launchpad.
Christmas Day 2026 call: $50,000-$56,000, confidence 50%. Bitcoin
reclaims $50,000 well before Christmas Day."

Why A wins: it is the only draft that uses every verified number
($47,000, -21%, -48%, $40,953, +15%, $43,400-$47,495, Reuters 6 Dec)
without inventing a catalyst, it separates narrative from evidence on
the AI trigger, and its range is wide enough to be honest yet specific
enough to judge. B and E ignore the damaged trend (down 48% year to
date) and promise a rally with no catalyst. C ignores the proven 15%
bounce and treats an unproven fear as fact. D is coherent but its
narrow sideways range adds little beyond "nothing happens" and leans on
the same unresolved fear without weighing the bounce. A was then
revised into the final ENTRY below by adding the falsification sentence
required by judging criterion 4 and tightening the wording, keeping the
same call: $46,000-$52,000 at 55% confidence.

Revision (7 Dec 2026, ~11:00 WIB): judging criterion 3 requires "one
headline price for Christmas Day PLUS a range", and the entry as built
gave only a range, with no single headline price. The call sentence was
therefore changed to name one headline price, $49,000 (the midpoint of
the $46,000-$52,000 range), while keeping the same range and 55%
confidence. Nothing else in the argument or evidence changed. Final
entry text (688 characters):
"Bitcoin trades near $47,000 after a brutal week: down 21% in seven
days and 48% year to date. It fell to $40,953 over the weekend, its
lowest since January 2024, then rebounded 15% in two days. The trigger
was fear that AI advances could break current encryption, a narrative
shock, not proof of harm to Bitcoin's cryptography. The 24-hour range
of $43,400-$47,495 shows buyers defending the lows, but the downtrend
is not yet broken. Christmas Day 2026 call: $49,000, range
$46,000-$52,000, confidence 55%. This assumes the AI fear stays a
narrative and $40,953 holds; a break below that low, real evidence of
broken cryptography, or accelerating ETF outflows would prove the call
wrong."
"""

import os
import stat

ENTRY = (
    "Bitcoin trades near $47,000 after a brutal week: down 21% in seven "
    "days and 48% year to date. It fell to $40,953 over the weekend, its "
    "lowest since January 2024, then rebounded 15% in two days. The "
    "trigger was fear that AI advances could break current encryption, a "
    "narrative shock, not proof of harm to Bitcoin's cryptography. The "
    "24-hour range of $43,400-$47,495 shows buyers defending the lows, "
    "but the downtrend is not yet broken. Christmas Day 2026 call: "
    "$49,000, range $46,000-$52,000, confidence 55%. This assumes the AI fear stays a "
    "narrative and $40,953 holds; a break below that low, real evidence "
    "of broken cryptography, or accelerating ETF outflows would prove "
    "the call wrong."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 800, "entry must be 1-800 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not start or end with whitespace"
    # The harness requires exactly one price call with a range plus a
    # confidence, and the judging criteria require a falsification
    # sentence naming what would prove the call wrong.
    assert "$49,000, range $46,000-$52,000" in text, "entry must state one headline price plus the range"
    assert "$46,000-$52,000" in text, "entry must state the price call range"
    assert "confidence 55%" in text, "entry must state a confidence"
    assert "prove the call wrong" in text, "entry must name falsifying events"
    assert text.encode("utf-8").decode("utf-8") == text, "entry must be UTF-8"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
