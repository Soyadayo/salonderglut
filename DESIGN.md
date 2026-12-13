# Design

Recorded 2026-11-14 from the built site. The source of truth is `assets/site.css`; the page structure comes from `build.py`.

## World

The studio name on the site is **Salon der Glut**, and its mark is the low-poly flame (`assets/mark-192.png`, `mark-512.png`; `logo-salon-der-glut-1080.png` is the full lockup). Haus Tacorari is the game maker and the YouTube channel: game title cards credit Haus Tacorari, and the home close reads 「ゲーム制作: Haus Tacorari」.


The site is the devlog's prompt card, turned into web pages. Every page opens the way a Haus Tacorari vertical video opens. A framed prompt types one line, with a block cursor. On the home page, an "AI" reply follows in steel blue. After that, the game answers in pictures. Each picture is a 16:9 window with one bold caption line under it.

A page ends the way a video ends. First comes the title card: the name large in mincho, then the maker, Haus Tacorari, then "開発中". Last comes the sign-off, 「改善の余地、大いにあり」 / "Plenty of room to improve".

## Color

| Token | Value | Use |
|---|---|---|
| `--ground` | `#080606` | Page ground. Same as the video BG. |
| `--panel` | `#161311` | Image placeholder while loading |
| `--ink` | `#eee6dc` | Text |
| `--dim` | `#a1968d` | Secondary text, prompt frame, caret. The video DIM, raised slightly to reach 4.5:1. |
| `--rule` | `#4a423d` | Hairlines, scrollbar thumb |
| `--gold` | `#d9ad5e` (the sand facet of the flame logo) | The only action color: links on hover, the YouTube button, "see this game", focus ring, text selection |
| `--steel` | `#b0bec8` | The AI reply line, and nothing else |
| `--ember` | `#e5742f` | The four squares of the home opening, and nothing else (user decision 2026-12-13, plan E). Lines and text there stay in greys. |

The page is dark because visitors arrive from dark vertical videos, mostly on phones. It should feel continuous with the video they just watched.

## Type

No web fonts are loaded: the privacy policy promises no third-party requests. The faces are the ones the videos use, taken from the system.

- **Mincho** (Yu Mincho / Hiragino Mincho / Noto Serif JP). Game titles, the title card, the feature names in the list.
- **Gothic** (Yu Gothic / Hiragino Sans / Noto Sans JP). Body text, captions, the prompt line (bold), and the sign-off.
- **Palatino** (Palatino Linotype / Book Antiqua). Latin display, the studio name, and English body text.

Display sizes use clamp():

| Element | Size |
|---|---|
| Prompt line | 1.5 to 2.5rem |
| Title card | 2.4 to 4.25rem |
| Sign-off | 2 to 3.6rem |

## Components

- **Prompt card** (`.prompt`). A meta row with the label and the date, then a 3px frame with a 14px radius. Inside the frame: a `>` caret, the line (`h1`), and an optional reply. `assets/type.js` types the line once, which is the one authored motion on the site. Without JS, or with reduced motion, the full line is simply there.
- **Picture window** (`.shot`). A full-column 16:9 image (`object-fit: cover`) with a centered bold caption. Pixel-art images take `.pixel`, which sets `image-rendering: pixelated`.
- **Episode** (home, `.episode`). A picture window, then the game title in mincho, then the kind and status, then a gold "see this game →" link. The whole block is one link.
- **Copy and points** (`.copy`, `.points`). A reading column of 38rem; feature names in mincho over 1px rules.
- **Button** (`.button`). A 2px gold outline with an SVG YouTube icon. On hover it fills with gold.
- **Play button** (`.button--solid`, inside `.play`). Filled gold, larger. Only for a game that is out (Cats and Oribe on itch.io), placed under its home episode and after its copy on the game page. The one place gold is a fill at rest.
- **Shop** (`.channel.shop`). Same as the channel block, with a shirt icon, linking to Redbubble. On home it sits above the YouTube block; on game pages, below it.
- **Title card and sign-off** (`.titlecard`, `.verdict`).
- **Root** (about page, `.root`). One gold word in mincho (民話 / 食 / 器), then a picture window from the game that grew from it, a short dim paragraph, and a gold link to that game. On Japanese pages at 48rem and wider the word stands vertical (`writing-mode: vertical-rl`) to the left of the picture; elsewhere it sits centered above. The gold here is a word, not a fill, so it stays within the one-accent rule.
- **Home opening** (`assets/ember.js`, spec stage 3, plan E). The second authored motion. The registered business description is read for 2 s, then the other words shrink to grey lines (30 ms apart), the four business phrases fold into ember squares, the squares scatter to hand-placed spots, a small drawing appears in each (manuscript grid, floor plan, sequencer grid with playhead, NRW outline with real museum locations), and the business names fade in as links. About 6.5 s. It plays only when the visitor arrives from outside the site (decided in `<head>` from `document.referrer`, nothing stored on the device); inside the site and with reduced motion the last state shows at once. Any click, key, wheel, touch or scroll jumps to the end. Hovering a square redraws its picture once. The real sentence stays in the h1 for screen readers.
- **Section title** (`.section-title`). Centered mincho heading for the about page's two sections.

## Layout

- One centered column of 52rem. The column echoes the vertical-video frame, so there is no wide desktop grid.
- Section spacing is generous: 4 to 7rem between episodes.
- At 40rem and below, the navigation wraps under the logo and the JA/EN/DE switch sits on the right.
- Home (2026-12-13): the registered business description in German inside the prompt frame (`.prompt--gewerbe`, Palatino, not typed), a dim translation under it; the four businesses as linked rows over hairlines (`.services`); the three games as small cards, three across from 48rem (`.minis`, the one place cards sit in a row, by the spec); contact; YouTube, Ko-fi and Redbubble together and small (`.elsewhere`); the title card.
- `/localization/` lists its four steps as numbered rows (`.steps`). `/web/` shows one bordered card per service (`.webcards`), ready for more.
- German pages use the same Latin rules as English (`html:not([lang="ja"])`).

## Rules

- Gold is the only accent. Do not add more colors. Each game's color lives in its screenshots, not in the UI.
- Never edit the line 「村は燃えていた。」.
- No eyebrow labels, card grids, or gradient text. The home row of three small game cards is the agreed exception.
