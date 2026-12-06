# Design — THE WORLD, 6 December 2026

## Idea

A newspaper front page is the most legible possible summary of a day's
news: a judge that can see images reads it exactly the way a picture
editor reads a front page — masthead and date first, then the lead, then
the rest in descending order of weight. No single illustration could carry
twelve stories; a front page can, and every word on it is real reporting
from 6 December 2026.

## Hierarchy

1. **Masthead + date.** "THE WORLD" in a heavy serif, the date in red
   beneath it, so the day is unmistakable at a glance.
2. **Lead, full width, red bar.** The Fort Hood execution is the day's most
   consequential story (first US military execution in decades) and gets
   the biggest headline and a two-line deck.
3. **Two-column rows.** Four more stories in two rows — China tunnel fire,
   Pakistan mine attack, the F-16 crash, Waltz as press secretary — each
   with a kicker (region + place), a two-line serif headline, a short deck,
   and a small drawn icon (flame, mountains, jet, capitol dome).
4. **Full-width closer.** The MI6 chief's 600,000 Russian war dead figure
   is a single-line headline with a two-line deck.
5. **"Also today" ticker.** Six further stories in one band, so the page
   covers twelve stories in total without crowding the main grid.

## Craft choices

- Warm newsprint paper (`#f7f2e7`), black serif headlines, red kickers —
  the palette of a broadsheet, not a slide deck.
- All text is drawn with Pillow from the DejaVu fonts, so every headline
  is spelled exactly as written — no generated-text artefacts.
- Icons are simple geometric PIL shapes; they mark each story's subject
  without pretending to be photographs.
- The program itself only copies the finished PNG: deterministic,
  offline, and under the 1 MiB / 1024×1024 gate by a wide margin
  (about 138 KB).
