# Lumina

A calm habit tracker for the night sky. Every check-in lights a real star, and finished habits become real constellations you keep.

**Try it:** https://whattamenon.github.io/lumina/ — open it on your phone and choose *Add to Home screen* (Android: Chrome menu → *Install app*; iPhone: Safari → Share → *Add to Home Screen*).

> Status: prototype for friends testing (December 2026). It has no account and no server, and everything stays on your phone.

## How it works
- **Choose 1–3 habits** and draw a constellation card for each. Add more later from the dashed *Add a habit* tile on Tonight.
- **Hold a habit to light tonight’s star.** Each day ends at midnight. Lit one by mistake? Hold it again to undo tonight’s star.
- **Finish a constellation** to keep its card, then draw the next one.
- **Two rest days a month** per habit are used automatically. With none left, the glow fades, but stars are never taken away.
- **Away 7+ nights?** You’ll see a welcome back, and each check-in lights two stars that night.
- **New sky layers** unlock at 1, 4, 8 and 12 constellations (12 are in the app for now).
- **Trends** shows nights kept, streaks, a five-week view and each habit’s last 30 nights.

## Project structure
| Path | What it is |
|---|---|
| `src/template.html` | The whole app: markup, styles and script |
| `src/card-back.svg`, `src/card-front.svg` | Card artwork, inlined at build time |
| `build.py` | Builds `index.html` from `src/` (Python 3, no dependencies) |
| `index.html` | The built app that GitHub Pages serves. Don’t edit it by hand |
| `manifest.webmanifest`, `icons/` | Install details and app icons (`icons/source.png` is the master artwork) |
| `sw.js` | Service worker: offline support and updates |
| `brand/wordmark.svg` | Master Lumina wordmark (animated on the splash) |
| `tools/make_icons.py` | Regenerates every app icon from `icons/source.png` (needs Pillow) |
| `CHANGELOG.md` | What changed in each push |

## Develop
```bash
python3 build.py              # rebuild index.html after editing src/
python3 -m http.server 8000   # then open http://localhost:8000
```
Before each release, bump `VERSION` in `sw.js` so installed phones pick up the new build. Tap **SCREENS** (top right) for the dev panel: jump to any screen, simulate missed nights, and try each haptic pattern.

## Platform notes
- **Haptics:** Android Chrome. iPhone Safari gives only single ticks on taps. Vibration is blocked inside embedded previews, so test on the live site.
- **Reminders:** fire on time while Lumina is open or still running in the background, and catch up as soon as it’s opened. Delivery while the app is fully closed needs Web Push (not built yet). Settings → Reminders has *Send a test*.
- **Data:** stored in this browser’s local storage. Use *Settings → Back up your sky* to save a file; *Restore from backup* brings it back.
