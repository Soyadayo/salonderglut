# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Static HTML/CSS with no build step (user decision, 2026-11-14). Published with GitHub Pages straight from the repository. Any JavaScript must be small and optional; every page reads correctly without it.

## Users

The main visitors are players. They arrive from the Haus Tacorari YouTube Shorts, Instagram Reels, or a shared link, usually on a phone, and want to know what each game is, what it looks like, and whether it is worth following.

Secondary visitors, served by the same pages without changing their priority: reviewers of the YouTube API audit, who need the privacy policy; press, publishers, and grant juries, who need the studio's contact address.

## Product Purpose

This is the studio site for Salon der Glut, whose devlog channel on YouTube is Haus Tacorari. It introduces three games in development and links to the devlog channel. Success means a player can tell the three games apart within a few seconds and understand each one's world. The privacy policy must also live at a stable public URL.

## Positioning

Haus Tacorari films how its games are made, prompt by prompt, and says plainly what is AI work and what is handmade. The story text and the music of *Stella Is a Wolf* are the author's own.

## Operating Context

- New devlog episodes appear on YouTube on Tuesdays (Stella), Fridays (the maker's dev diary), Sundays (Cats and Oribe), and Wednesdays and Saturdays (game news). YouTube is Japanese only; English versions go to X.
- The site is maintained by one person, sometimes with Claude. Pages must be easy to edit by hand.

## Capabilities and Constraints

- Two languages, Japanese and English, on separate pages with a JA/EN switch. Japanese is primary.
- Pages: home, Stella Is a Wolf (`stella`), Cats and Oribe (`oribe`), Tsukumogami Board (`tsukumogami`), the maker's page (`about`, 作り手), privacy policy (`privacy`).
- English game titles are provisional.
- No analytics, cookies, or third-party trackers. The privacy policy says so, and the site must keep that true.
- Platforms: Stella is for PC. Cats and Oribe is for YouTube Playables. The Tsukumogami Board has no platform decided yet, so the site must not state one.

## Brand Commitments

- On the site, the studio is **Salon der Glut** (changed 2026-11-14). The logo is the low-poly flame from `stella-devlog/_channel/logo_options/v3_2_tentacle_flame.png`, with the text redrawn as SALON DER GLUT. **Haus Tacorari** is the name of the game maker and the YouTube channel (user decision, 2026-11-14): game title cards and the home page's closing line credit Haus Tacorari, while Salon der Glut names the site.
- The channel logo assets are in `C:\Users\salon\Videos\stella-devlog\_channel\` (`logo_mark_1080.png`, `logo_wordmark.png`, `logo_wordmark_dark.png`).
- Stella's story opens with the line 「村は燃えていた。」 / "The village was burning." The author wrote it, and it must not be edited.
- The contact address is haustacorari@gmail.com. The user confirmed it can be public.
- The maker's personal name appears only in the Impressum and the privacy policy, where German law requires it (user decision, 2026-12-02). Everywhere else, including the about page, the maker is Haus Tacorari.

## Evidence on Hand

- Copy, in Japanese and English and approved by the user: `CONTENT.md`.
- Screenshots in `images/`:
  - Stella: title screen, burning village, battle, running on four legs
  - Cats and Oribe: opening, stacking, battle, map
  - Tsukumogami Board: board views
- No trailers, prices, release dates, store pages, press quotes, or awards exist yet. None may be invented.

## Product Principles

1. The games come first. Each one should feel like itself, not like a template.
2. Never claim what is not decided: no dates, prices, or platforms beyond the ones listed above.
3. Be honest about AI use, in the wording the user approved.
4. It must work on a phone, because most visitors come from vertical video.
