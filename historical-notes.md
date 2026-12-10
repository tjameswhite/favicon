# Historical tests and results

This test was first run nearly six years ago. The results below are largely outdated and kept only for completeness. The table and notes below record the original test run. They are still the only results here for Firefox, Opera, iOS, iPadOS, Android, and Windows. The notes identify iOS 13/14, Windows 10, and Edge 18, but do not record a complete test date, browser build, or operating-system build.

The tests looked at browser tabs, bookmarks, new-tab pages, reading lists, mobile Home Screen icons, and Windows taskbar and Start menu pins.

In addition to the 25 image files, `browserconfig.xml` and `site.webmanifest` provide metadata for Windows tiles and web-app icons. The Windows tile configuration is legacy platform-specific metadata, not a requirement for ordinary browser favicons.

| Icon | Browser tab    | Bookmark       | New Tab | Reading List | Home Screen | Taskbar (Win10) | Start menu (Win10) |
| ---- | -------------- | -------------- | ------- | ------------ | ----------- | --------------- | ------------------ |
| 16   | Si, F, E(18)   | F, E(18)       |         |              |             |                 |                    |
| 32   | Sm,C,F,E,B,V,O | Sm,C,F,E,B,V,O | C,E     |              |             | E(18)           |                    |
| 48   |                |                | O       |              |             |                 |                    |
| 70   |                |                |         |              |             |                 | Small              |
| 120  |                |                |         |              | iPhone      | E               |                    |
| 150  |                |                |         |              |             |                 | Large              |
| 152  |                |                |         |              | iPad        |                 |                    |
| 180  |                |                | Sm,F    | Sm,Si        | Si\*        |                 |                    |
| 192  | (C,E,V,B)\*\*  | Android        |         |              | Android     | E               |                    |
| 228  |                |                | F\*\*\* |              |             |                 |                    |
| SVG  | Sm             |                |         |              |             |                 |                    |

\* iOS used the 120 icon and iPadOS the 152; both fell back to 180 when those sizes were missing.

\*\* Chrome, Edge, Vivaldi, and Brave downloaded the 192 manifest icon but never showed it.

\*\*\* Firefox preferred the 228 icon for the new-tab page and fell back to 180 when it was missing.

Key:

- F: Firefox
- C: Chrome
- B: Brave
- V: Vivaldi
- O: Opera
- Sm: Safari macOS
- Si: Safari iOS/iPadOS
- E: Edge (Chromium)
- E(18): Edge 18

## Notes from the original test run

In the tested Chromium-based browsers, the manifest and its 192px icon were downloaded, but the icon was not observed in the tested browser UI. The 192px icon was used for Android Home Screen installation in those tests. These observations are version-specific and should not be assumed for current browsers.

The Windows 10 tests found different behavior between Edge 18 and Chromium-based Edge. The 70px and 150px icons and `browserconfig.xml` were only relevant to the tested Windows tile experience; keep them only if testing that legacy platform behavior.

The Windows 10 taskbar tests observed Edge 18 using the 32px icon, while Chromium-based Edge used 192px when available and otherwise fell back to 120px or 32px.

The Apple Home Screen tests were done with iOS 13 and 14. They observed iOS using the 120px icon, iPadOS using 152px, and both falling back to 180px when smaller icons were unavailable. The test markup used `apple-touch-icon-precomposed`; current markup uses the standard `rel="apple-touch-icon"` relation.

Opera Speed Dial was the only tested context that used the 48px icon; without it, Opera used a screenshot.

The tested Chromium-based browsers used the 32px icon for tabs, bookmarks, and new-tab pages.

Firefox used the 32px icon for tabs and bookmarks, or the 16px icon when available. For the new-tab page, it preferred 228px and fell back to 180px.

Safari on macOS used 32px for tabs and bookmarks, and 180px for Reading List and the new-tab page. In the original SVG test, it used the SVG for the tab only.
