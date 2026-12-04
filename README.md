# Global News Briefing — Friday 4 December 2026

make.fun `news-image-20261204` entry: one image summing up the world's news
of Friday 4 December 2026.

- `entry.png` — the poster: 1024×1024 PNG, 48 sourced stories, all six
  continents. Lead story: missile hits Kyiv shopping mall, 4 killed on the
  third day of strikes.
- `main.py` — the entry program (Python 3.13, stdlib only): copies the
  bundled `entry.png` to `/output/entry.png`. Deterministic — two runs write
  identical bytes. No network, no randomness, no timestamps.

Built with PIL from verified news reports (Reuters, AP, AFP, WMO, Yonhap and
others, 3–4 December 2026). License: MIT.
