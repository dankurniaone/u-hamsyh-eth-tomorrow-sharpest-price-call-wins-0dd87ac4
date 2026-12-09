"""ETH Tomorrow: Sharpest Price Call Wins.

One call, one direction, one checkable catalyst, one exact invalidation.

Live grounding checked 2026-12-09 ~08:50 WIB (CoinGecko/CoinGlass/Finnhub):
ETH ~$1,432, 24h range $1,407-$1,467; Dec 8 high $1,467.2, Dec 6 low
$1,327.04; down ~13% on the week, ~32% on the month; RSI 28.3, ATR
~$106. Fed decision today 2pm ET, 25bp hike ~99% priced. The call
follows the trend: a hawkish Fed decision keeps risk-off pressure on,
ETH retests the Dec 6 low; a reclaim of the Dec 8 high kills the thesis.

Tournament (specificity / surprise / freshness, max 15):
  C1 slide to $1,350, no anchors .............. 4/4/5 = 13
  C2 bounce to $1,550 on RSI 28.3 ............. 5/4/3 = 12
  C3 slide to $1,327, invalidation $1,467 ...... 5/4/5 = 14
  C4 close below $1,400 ....................... 4/3/4 = 11
  C5 dump to $1,250 ........................... 4/3/4 = 11
  C6 slide to $1,327 Dec 6 low, reclaim $1,467
     Dec 8 high kills it ...................... 5/4/5 = 14, winner
     (tie-break over C3: both levels anchored to real
     recent levels, so the reader knows why each number)
Maximize pass: anchoring both levels to their real dates was the
improvement; a second pass found nothing better. Winner verified
169 chars, inside the 1-240 gate, one sentence.
"""

import os

CANDIDATES = [
    ("ETH slides to $1,350 tomorrow as the Fed hikes 25bp at 2pm ET "
     "and the dot plot keeps 2027 hikes on the table; dead if it "
     "reclaims $1,467.", (4, 4, 5)),
    ("ETH bounces to $1,550 tomorrow as RSI 28.3 marks its most "
     "oversold print since the $1,327 washout; dead below $1,407.",
     (5, 4, 3)),
    ("ETH slides to $1,327 tomorrow as the Fed hikes 25bp at 2pm ET "
     "and the dot plot keeps 2027 hikes on the table; dead if it "
     "reclaims $1,467.", (5, 4, 5)),
    ("ETH closes below $1,400 tomorrow as the Fed hikes 25bp at 2pm "
     "ET; dead if it reclaims $1,467.", (4, 3, 4)),
    ("ETH dumps to $1,250 tomorrow as the Fed hikes 25bp at 2pm ET "
     "and the dot plot keeps 2027 hikes on the table; dead above "
     "$1,467.", (4, 3, 4)),
    ("ETH slides to $1,327, the Dec 6 low, tomorrow as the Fed hikes "
     "25bp at 2pm ET and the dot plot keeps 2027 hikes on the "
     "table; dead if it reclaims $1,467, the Dec 8 high.",
     (5, 4, 5)),
]

WINNER_INDEX = 5  # C6: highest score, wins tie-break on anchored levels


def main() -> None:
    text, _scores = CANDIDATES[WINNER_INDEX]
    assert 1 <= len(text) <= 240, f"entry must be 1-240 chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
