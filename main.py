"""Cold email formula any sales team can send.

Writes one copy-paste-ready formula to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

# The formula is deliberately product-agnostic: every bracket is a
# fill-in a rep can complete from a prospect's public footprint in
# about a minute, and the single reply-word call to action keeps the
# ask to one keystroke instead of a calendar negotiation.
ENTRY = """SUBJECT (pick one):
1. [Company]'s [pain] - quick fix?
2. Saw [trigger] at [Company]
3. [First name], worth 12 minutes?
4. How [peer company] cut [pain] by [result]

Hi [First name] - saw [Company] just [trigger: hired / launched / opened ___], which usually means [pain] starts eating [team]'s week. We help teams like [peer company] [outcome] without [usual cost or hassle], typically within [timeframe].

Worth a look? Reply "send" and I'll share the 3-step breakdown for [Company] - no deck, and no call unless you ask for one.

- [Your name], [role], [your company]

FOLLOW-UP (3 days later, same thread):
Hi [First name], floating this up once. If [pain] is not a priority this quarter, reply "later" and I'll close the loop. If it is, reply "send" and the breakdown is yours today.

FILL-INS (60 seconds): trigger = one true, recent fact about them; pain = the cost it creates; peer company = a similar team you helped; result = their number. Delete this line before sending.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
