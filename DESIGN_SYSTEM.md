# Portfolio design system

## Direction

A developer-OS direction would support terminal sequences and orbital motion, but its controls would have little meaning inside a README. A monochrome studio would give the gallery a strong grid and excellent still-state readability, but less separation between the introduction and product work. The selected editorial direction uses a serif title and layered device contours, borrowing the quiet grid of the studio. The two-column hero is an illustration. GitHub renders the text, navigation and product catalogue underneath it.

## Visual grammar

| Element | Specification |
| --- | --- |
| Ground and type | Deep petrol #132A2A, paper #FFF8E9, supporting text #D5E8DC. Mint #98C6AE outlines the device. Copper #F5B18C marks the orbit. |
| Typography | Georgia italic for the second title line, Georgia roman for the first. Verdana for labels and byline. Installed system fallbacks keep files self-contained. Native GitHub typography for all prose. |
| Composition | 960 × 334 hero. Text begins at x=46. Art centres at x=756. A 28-unit grid is restricted to the illustration. The outer radius is 18 and the screen radius is 20. |
| Spacing | Base rhythm of 4, 8, 16 and 32 units. Larger optical offsets balance the italic title. Screen details use 1–3 unit strokes. |
| Motion | Linear 38-second orbit, alternating nine-second glow, single 800ms byline arrival. CSS reduced-motion stops all three. Complete outlines and text exist without animation. |
| Project images | Use publisher screenshots with a 220-pixel height for selected work and 145 for archive views. Link each thumbnail to its store. Retain readable text links. |
| Theme | GitHub supplies surrounding light/dark colours. The hero and calendar have opaque grounds in both modes, keeping their internal contrast independent of the page. |
| Activity | A week is one column. Sunday is the top cell. Levels follow the public GitHub calendar. The number counts days with recorded activity within the labelled date range. |

## Maintenance

Edit descriptions and store links in README.md. Keep personal implementation claims separate from product capabilities. For the calendar, run python scripts/update_activity.py from a checkout. It uses the public contribution page, validates the complete displayed date interval and writes only after successful parsing. The included workflow runs on Mondays or manually once installed in a repository that allows workflow writes. Generation failures leave the existing asset in place.

The reference galleries informed the native Markdown composition. The typing, capsule, metrics, snake, Pac-Man and 3D contribution projects informed the choice of self-contained SVGs and a calendar with a textual equivalent. Artwork and implementation in this package are original.
