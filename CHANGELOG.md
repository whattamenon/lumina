# Changelog

Each push gets an entry here: what changed, why, and what to test. Newest first.

## v0.1.4 — 3 Dec 2026 · Tonight fits one screen, atlas detail page

**Why:** feedback from testing on the phone.

### Fixed
- **Tonight needed scrolling with 3 habits** (the third tile hid under the tab bar).
  - The layout now fits any phone height: the sky shrinks to the space that's left and the tiles stay full size.
  - Tiles are a little tighter with 3 habits. The "x of 3 lit" count moved into the date line.
  - The first-visit hint is placed just above the tiles.
- **Tapping a habit that's already lit did nothing.** It now opens that habit's detail page.

### Added
- **Atlas constellation page:** a full screen in place of the small sheet. It has three states:
  - **Collected:** the gold card, Complete panel (stars, nights, date), every star with the night it was lit, the fact, and Save image / Share card.
  - **In progress:** the figure lit so far, a progress bar, stars / nights / to go, and when the next star is due.
  - **Not started:** the outline and how it can turn up.
- Star dates are kept when a constellation is finished, so the collected page can list them.

### Test on your phone
1. With 3 habits, Tonight shows everything without scrolling.
2. Light a habit, then tap it: its detail page opens.
3. Atlas → tap a collected, an in-progress and an untouched constellation.

## v0.1.3 — 3 Dec 2026 · Wordmark splash, white-star icon

**Why:** the brand wordmark and the updated icon replace the stand-ins.

### Changed
- **Splash:** the Lumina wordmark (`brand/wordmark.svg`) replaces the typed name and the old halo, as inline SVG (no extra download). The sequence runs about 2.6 s, and tapping skips it:
  1. The star ignites with a spring and a bloom of light (0.35 s).
  2. Its orbit sweeps in around it (0.95 s).
  3. L-U-M-I-N-A rise out of a soft blur one after another (from 1.45 s).
  4. The tagline and the Begin button follow.
  5. Afterwards the star breathes gently.
  Reduce Motion shows the finished wordmark straight away. The wordmark’s inner-shadow filters were dropped: they’re invisible at phone size and cost rendering time.
- **App icon:** new master with a white star (`icons/source.png`). Every size was regenerated, including the install sheet tile.

### Added
- `tools/make_icons.py`: one command rebuilds all icons from the master artwork.

### Test on your phone
1. Settings → Reset prototype to see the splash again from the start. Check that the star, orbit and letters land in that order without stutter.
2. Reinstall Lumina (or wait for the launcher to refresh) to see the white-star icon.

## v0.1.2 — 3 Dec 2026 · First-star fix, card feel

**Why:** feedback from the first test on a phone.

### Fixed
- **“Hold to light your first star” looked stuck.** The habit tile was trapped under the dimmed overlay, and the instruction sat below the bottom of the screen on shorter phones.
  - The first habit now sits above the dim with a soft pulsing glow, and the other habits fade back.
  - The instruction is placed just above the tile on any screen size and says what to do: “Press and hold Exercise”.
  - It repositions when the screen size changes.
- **Blue flash when tapping a card** (and other buttons) on Android: the browser’s tap highlight is removed. Keyboard focus rings still show for keyboard users.

### Changed
- **Card switching** on Choose your sky is 15% slower (0.32 s → 0.37 s), so bringing a card to the centre feels less abrupt.
- Offline cache bumped to `v0.1.2`.

### Test on your phone
1. Settings → Reset prototype, then go through first run: on the first-star screen the first habit should glow and the instruction should sit right above it.
2. On Choose your sky, tap the side cards: no blue flash, and a slightly slower swap.

## v0.1.1 — 3 Dec 2026 · App icon

**Why:** the real Lumina icon replaces the placeholder star.

### Changed
- **App icon:** the gold serif L with an orbiting star, from `icons/source.png`.
  - Clean versions are generated for every place the icon appears: a rounded icon for desktop/Windows (192, 512), a full-bleed maskable icon for Android with the mark inside the safe circle, an opaque iPhone home screen icon (180) and a favicon (64).
  - The bevelled edge in the master artwork is removed, so launchers draw their own shape.
- **Add to home screen sheet:** shows the new icon instead of the star tile.
- **Offline cache:** bumped to `v0.1.1` so installed phones pick up the new icon.

### Test on your phone
1. If Lumina is already installed, open it once with a connection, close it, then reopen it. The icon in the launcher can take a while to refresh on Android; reinstalling shows it at once.
2. Check that the icon fills the launcher's shape cleanly, with no dark ring or bright edge.

## v0.1.0 — 3 Dec 2026 · First upload

**Why:** to test on a real phone. The artifact preview can’t install the app, work offline or vibrate.

### Added
- **The app**, moved over from the prototype artifact: first run, card draw, Tonight, constellation detail, Sky Atlas, add/edit/delete habit, settings, backup banner, new sky layers, splash.
- **Install and offline:** `manifest.webmanifest`, app icons (a placeholder gold star until the logo is chosen) and `sw.js`. The app opens offline after the first visit, and installed phones update on their next open.
- **Night model:** each night ends at 04:00. Rollover happens on open, on return to the app, and every minute.
- **Missed nights:** two rest days a month per habit, used automatically, with a note on Tonight. With none left the constellation fades, and tapping it opens the fading sheet. Away 7+ nights shows the welcome-back sheet and ×2 stars that night.
- **Constellation complete:** keepsake card screen, Share/Save as a 1080×1920 image, “Draw your next constellation”, then a new sky layer if one is due.
- **Haptics (Android):** swell while holding, ignite with a ringing tail, a pattern that travels along the line to each new star, card deal ticks, flip whoosh, keep “seal”, reshuffle riffle, completion swell with sparkles, a faint flick for shooting stars (at most every 20 s), switch clicks. On/off in Settings. Each pattern can be tried from the dev panel.
- **Data safety:** versioned storage (`lumina-v1`, migrates the old `zora-proto` data); damaged data is kept aside instead of wiped; backup saves a JSON file; restore with a confirm step; warning when storage is full; open tabs stay in sync; “Copy diagnostics” in Settings.
- **Button system:** Moonlight (everyday), Gilt (card moments), Aurora (rare reveals), Ring, Constellation (reshuffle), star switches.

### Known gaps
- Reminders don’t send notifications yet (needs Web Push).
- The dev panel is visible to everyone, which is on purpose for testing.
- iPhone: no vibration patterns, and Safari may clear data for an app that isn’t installed, so install it to the Home Screen.

### Test on your phone
1. Open the site in Chrome on Android and install it.
2. Run first run through to the first star: feel the swell and the ignite.
3. Dev panel → *Miss 2 nights*, *Miss 5 nights*, *Away 10 nights*, *Finish a constellation*.
4. Dev panel → Haptics: try each pattern and note which feel too strong or too weak.
5. Turn on airplane mode and reopen the installed app: it should still load.
