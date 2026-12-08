# squicons - Icons for Favicon Testing

Squicons is a test set for seeing which icons browsers and operating systems select in different contexts. It contains 24 PNG files named for their pixel dimensions and one SVG favicon.

Icon selection depends on the browser, operating system, and where the icon is shown. This collection makes it possible to test those choices rather than assume that one size works everywhere.

## Current baseline

For a typical website, a 32x32 PNG is a good browser-tab favicon baseline. A 16x16 PNG can help with contexts or older clients that request a smaller icon. Consider also providing `/favicon.ico` at the site root for legacy clients or software that probes that conventional path.

Use a 180x180 PNG with `rel="apple-touch-icon"` for Apple Home Screen icons. If the site is installable as a web app, keep the 192x192 and 512x512 icons in the web app manifest. These serve different contexts; the manifest icons are not replacements for ordinary browser favicons.

SVG is an optional additional favicon, not a universal replacement for PNG: support varies, particularly in Safari versions before 26 and Opera Mini. The SVG link in `favicon.html` uses `sizes="any"` to identify it as scalable. In the December 2026 macOS tests below, every tested browser used the SVG for tabs and history whenever it was offered.

There is no fixed set of sizes that guarantees a particular icon in every browser surface. The recommendations above are a practical baseline, not a promise about what each browser will select.

## What current documentation says

Checked December 8, 2026. This is documented or reported behaviour, not the result of a test run. Bug reports describe what their authors observed and may change.

- **How browsers choose.** The HTML standard and MDN say browsers pick among `rel="icon"` links using their `media`, `type` and `sizes` attributes, and use the last one when several are equally suitable. They don't say how much weight each attribute gets, so browsers differ.
- **Safari and SVG.** Safari 26.0 (September 2025) added SVG icons and `data:` URL icons. Apple's announcement says SVG icons work everywhere Safari shows an icon, including tabs, bookmarks and Favorites.
- **Safari ignores dark mode inside SVG favicons.** A `prefers-color-scheme` media query inside an SVG favicon has no effect in Safari 26 ([WebKit bug 309949](https://bugs.webkit.org/show_bug.cgi?id=309949), confirmed, still open). Chrome and Firefox do switch. `squicon-svg.svg` uses such a query, so expect the light-mode colour in Safari.
- **Safari may not follow `sizes`.** An open WebKit report ([bug 315573](https://bugs.webkit.org/show_bug.cgi?id=315573)) says Safari prefers an ICO file over PNG or SVG and takes the largest image inside it. It also says WebKit reads only the first size in a `sizes` list such as `sizes="16x16 32x32"`. The report's author made these claims; WebKit hasn't fixed or confirmed all of them.
- **Apple Home Screen.** 180×180 is still the standard `apple-touch-icon` size: a 60-point icon at the iPhone's @3x scale. The same WebKit report says iOS still picks 120×120 and iPadOS 152×152 when those sizes are also offered, which matches the historical results below.
- **Safari Add to Dock (macOS).** Web apps added to the Dock take their icon from the web app manifest. The WebKit report says Safari 26 picks a 512×512 manifest icon over a larger one.
- **Chromium browsers (Chrome, Brave, Vivaldi, Edge).** Google, Brave, Vivaldi and Microsoft publish no rules for which size appears in tabs, bookmarks or new-tab pages. Third-party guides disagree, so the test kit below is the way to find out.

## How to

If you want to try for yourself, download the code and load it to your site.

You'll need to:

1. update your `<head>` with the contents of the `favicon.html` file.
2. Save the squicons in your site (`/image/` folder always makes sense...)
3. Update the `<link href>` in the HTML, browserconfig.xml, and site.webmanifest files to point to where ever you saved the squicons.
4. Load them to your server and test away.

## Run the test kit (macOS)

The `test/` folder runs the tests on your own machine, with no web server to set up. You need Python 3, which macOS provides.

1. From the repository folder, run `python3 test/serve.py`. It prints a set of `localhost` addresses for Safari, Chrome, Brave, Vivaldi and Edge. To list only some browsers, name them: `python3 test/serve.py Safari Chrome`.
2. Open each browser's addresses in that browser only. Each address is one variant of the icon markup:
   - **full:** everything in `favicon.html`
   - **no-svg:** the same without the SVG
   - **no-apple:** the same without the `apple-touch-icon` links
   - **baseline:** the set recommended above
3. The page lists where to look in that browser: tab, bookmarks, history, new-tab page, installed app and so on. Each PNG shows its own size, so write down the number you see, or `SVG`, `generic`, `screenshot`, `not shown` or `n/a`. Then press **Save results**.
4. Each page also lists the icon files that browser downloaded. Downloading a file doesn't mean the browser displayed it, but the list helps when an icon is too small to read.
5. When you're done, copy the Markdown under **All results as Markdown** and use it to update the results below.

Each browser and variant has its own port, so cached icons from one test don't carry over to the next. The server only accepts connections from your own Mac. Results are saved to `test/results/results.json` and the download log to `test/results/requests.csv`. Git ignores both files.

If you re-test the same browser and variant, delete the bookmark, shortcut or installed app first. Browsers keep favicons in their own databases even when the server says not to cache them. Deleting the page's history isn't always enough: Chrome and Safari both reused stored icons in a second run. For a completely fresh test, use a new browser profile, or change `BASE_PORT` in `test/serve.py` so every address is new.

## Test results: December 2026, macOS

Tested December 8, 2026 with the test kit on macOS 27.0.1:

- Safari 27.0.1
- Chrome 158.0.8127.108
- Brave 1.100.62
- Vivaldi 8.3.4191.52
- Edge 158.0.4370.61

Firefox, Opera, iOS, Android and Windows weren't tested this time; for those, see the historical results below.

Each cell gives the icon shown: its pixel size, `SVG`, `generic` (the browser's placeholder icon), `not shown`, or `n/a` (the browser has no such place). A dash means the place wasn't tested.

### With every icon in `favicon.html` (full)

| Where                                     | Safari | Chrome         | Brave | Vivaldi   | Edge |
| ----------------------------------------- | ------ | -------------- | ----- | --------- | ---- |
| Tab                                       | SVG    | SVG            | SVG   | SVG       | SVG  |
| Pinned tab                                | SVG    | SVG            | -     | -         | -    |
| Bookmarks bar                             | -      | SVG            | SVG   | SVG       | SVG  |
| Bookmarks list (Safari sidebar, manager)  | 180    | SVG            | SVG   | SVG       | SVG  |
| History                                   | SVG    | SVG            | SVG   | not shown | SVG  |
| New tab (Safari: Start Page Favorites)    | 180    | SVG            | SVG   | SVG       | SVG  |
| Reading List                              | 180    | -              | -     | SVG       | -    |
| Sidebar or vertical tabs                  | -      | n/a            | SVG   | n/a       | SVG  |
| Installed web app (Dock)                  | 192    | 512            | 512   | 192       | 192  |

### Without the SVG (no-svg)

| Where                                     | Safari | Chrome | Brave | Vivaldi   | Edge |
| ----------------------------------------- | ------ | ------ | ----- | --------- | ---- |
| Tab                                       | 32     | 32     | 32    | 32        | 32   |
| Pinned tab                                | 32     | -      | -     | -         | -    |
| Bookmarks bar                             | -      | 32     | 32    | generic   | 32   |
| Bookmarks list (Safari sidebar, manager)  | 180    | 32     | 32    | generic   | 32   |
| History                                   | 32     | 32     | 32    | not shown | 32   |
| New tab (Safari: Start Page Favorites)    | 180    | 32     | 32    | generic   | 32   |
| Reading List                              | 180\*  | -      | -     | -         | -    |
| Sidebar or vertical tabs                  | -      | n/a    | 32    | generic   | 32   |
| Installed web app (Dock)                  | 192    | 512    | 512   | 192       | 192  |

\* Safari shows the 180 icon in the Reading List, with the 32 icon next to the link.

### Without the Apple touch icons (no-apple) and with the recommended set (baseline)

All five browsers showed the same icons with the recommended set as in the full-set table. The Chromium browsers (Chrome, Brave, Vivaldi, Edge) did too without the Apple touch icons.

Without the Apple touch icons, Safari's Start Page Favorites, Reading List and bookmarks sidebar used the 228 icon, the largest `rel="icon"` PNG. The bookmarks sidebar also showed the SVG next to the link.

### What the results show

- **SVG wins for small icons.** All five browsers used the SVG for tabs and history whenever it was offered. The Chromium browsers also used it for bookmarks and on the new tab page.
- **Without the SVG, 32 is the PNG that shows.** The 16 icon didn't appear anywhere, although Safari downloaded it.
- **Safari's larger icons come from the Apple touch icon.** The bookmarks sidebar, Start Page Favorites and Reading List used the 180 Apple touch icon, with or without the SVG. With no touch icon at all, Safari fell back to the largest `rel="icon"` PNG (228).
- **The Chromium browsers fetch very little.** The download log shows each one fetching only the SVG (or the 32 PNG when there was no SVG) plus the manifest's 192 icon, and in most runs its 512 icon. Vivaldi never fetched the 512. None of them downloaded the Apple touch icons or the other PNG sizes.
- **Safari downloads nearly everything.** It fetched every linked icon size. It also tried `/favicon.ico`, `/apple-touch-icon.png` and `/apple-touch-icon-precomposed.png` at the site root, even though those aren't linked.
- **Installed apps use only the manifest icons.** Safari's Add to Dock, Vivaldi and Edge showed 192, while Chrome and Brave showed 512. Edge downloaded the 512 too but displayed the 192.
- **Vivaldi needs the SVG.** Without it, Vivaldi showed its generic icon in bookmarks, Speed Dial and panels, even though it downloaded the 32 PNG several times. Vivaldi's history page showed no site icons in any variant.
- **Safari's Frequently Visited section showed no icon for the test page** in any variant, so it isn't in the tables.

Chrome and Safari were tested twice. The tables use the second run, which corrected the first run's results for Chrome's new tab page and installed app and for Safari's bookmarks sidebar. In the second run, Chrome didn't download its favicon again, and Safari didn't download the SVG again with every icon linked. Both reused icons stored from the first run, although every result matched the first run apart from the three corrected cells.

## Historical tests and results

The table and notes below record the original test run; they are historical observations, not a current browser compatibility matrix. For the browsers covered in the December 2026 macOS tests, the results above replace them. They are still the only results here for Firefox, Opera, iOS, iPadOS, Android and Windows. The notes identify iOS 13/14, Windows 10, and Edge 18, but do not record a complete test date, browser build, or operating-system build.

The tests looked at browser tabs, bookmarks, new-tab pages, reading lists, mobile Home Screen icons, and Windows taskbar and Start menu pins.

In addition to the 25 image files, `browserconfig.xml` and `site.webmanifest` provide metadata for Windows tiles and web-app icons. The Windows tile configuration is legacy platform-specific metadata, not a requirement for ordinary browser favicons.

| Icon | Browser tab    | Bookmark       | New Tab | Reading List | Homescreen | TaskBar (Win10) | Startbar (Win10) |
| ---- | -------------- | -------------- | ------- | ------------ | ---------- | --------------- | ---------------- |
| 16   | Si, F, E(18)   | F, E(18)       |         |              |            |                 |                  |
| 32   | Sm,C,F,E,B,V,O | Sm,C,F,E,B,V,O | C,E     |              |            | E(18)           |                  |
| 48   |                |                | O       |              |            |                 |                  |
| 70   |                |                |         |              |            |                 | Small            |
| 120  |                |                |         |              | iPhone     | E               |                  |
| 150  |                |                |         |              |            |                 | Large            |
| 152  |                |                |         |              | iPad       |                 |                  |
| 180  |                |                | Sm,F    | Sm,Si        | Si\*       |                 |                  |
| 192  | (C,E,V,B)\*\*  | Android        |         |              | Android    | E               |                  |
| 228  |                |                | F\*\*\* |              |            |                 |                  |
| SVG  | Sm             |                |         |              |            |                 |                  |

Key:

- F: Firefox
- C: Chrome
- B: Brave
- V: Vivaldi
- O: Opera
- Sm: Safari macOS
- Si: Sarari iOS/iPadOS
- E: Edge (Chromium)
- E(18): Edge 18

### Notes from the original test run

In the tested Chromium-based browsers, the manifest and its 192px icon were downloaded, but the icon was not observed in the tested browser UI. The 192px icon was used for Android Home Screen installation in those tests. These observations are version-specific and should not be assumed for current browsers.

The Windows 10 tests found different behavior between Edge 18 and Chromium-based Edge. The 70px and 150px icons and `browserconfig.xml` were only relevant to the tested Windows tile experience; keep them only if testing that legacy platform behavior.

The Windows 10 taskbar tests observed Edge 18 using the 32px icon, while Chromium-based Edge used 192px when available and otherwise fell back to 120px or 32px.

The Apple Home Screen tests were done with iOS 13 and 14. They observed iOS using the 120px icon, iPadOS using 152px, and both falling back to 180px when smaller icons were unavailable. The test markup used `apple-touch-icon-precomposed`; current markup uses the standard `rel="apple-touch-icon"` relation.

Opera Speed Dial was the only tested context that used the 48px icon; without it, Opera used a screenshot.

The tested Chromium-based browsers used the 32px icon for tabs, bookmarks, and new-tab pages.

Firefox used the 32px icon for tabs and bookmarks, or the 16px icon when available. For the new-tab page, it preferred 228px and fell back to 180px.

Safari on macOS used 32px for tabs and bookmarks, and 180px for Reading List and the new-tab page. In the original SVG test, it used the SVG for the tab only.

## In short

For a normal website, start with a 32x32 PNG favicon. Add a 180x180 Apple touch icon for Home Screen use and 192x192 plus 512x512 manifest icons if supporting web-app installation. Add other sizes for a specific compatibility requirement or to reproduce the historical tests.

## Sources

- Current compatibility data checked December 8, 2026:
  - [Can I Use: PNG favicons](https://caniuse.com/link-icon-png)
  - [Can I Use: SVG favicons](https://caniuse.com/link-icon-svg)
- Release notes and bug reports checked December 8, 2026:
  - [Safari 26.0 release notes](https://developer.apple.com/documentation/safari-release-notes/safari-26-release-notes)
  - [WebKit: Safari 26 features (WWDC25)](https://webkit.org/?p=16993)
  - [WebKit bug 309949: SVG favicons ignore media queries](https://bugs.webkit.org/show_bug.cgi?id=309949)
  - [WebKit bug 315573: favicon, touch icon and manifest icon selection](https://bugs.webkit.org/show_bug.cgi?id=315573)
  - [MDN: `rel="icon"`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel#icon)
  - [RealFaviconGenerator: Is the Apple touch icon still 180×180?](https://realfavicongenerator.net/blog/apple-touch-icon-is-180x180-pixels-but-is-that-still-true)
- Standards and platform guidance:
  - [WHATWG HTML Standard: icon link type](https://html.spec.whatwg.org/multipage/links.html#rel-icon)
  - [MDN: web app manifest icons](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/icons)
  - [Apple: Configuring Web Applications](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html)
- [RealFaviconGenerator compatibility guide](https://realfavicongenerator.net/favicon_compatibility)
- [Favicon cheat sheet](https://github.com/audreyfeldroy/favicon-cheat-sheet)
