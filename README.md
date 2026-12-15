# Favicon Testing with Squicons

Squicons is a test set of favicons to help determine which icons browsers and operating systems select in different contexts. It contains 24 PNG files named for their pixel dimensions and one SVG favicon.

Icon selection depends on the browser, operating system, and where the icon is shown. This collection makes it possible to test those choices rather than assume that one size works everywhere.

## TL;DR

For a website today, the minimum is an SVG favicon and a 180×180 Apple touch icon. Every browser tested on macOS used the SVG for the tab. Safari uses the 180 for bookmarks, Favorites, and Reading List. To support Safari before version 26, add a 32×32 PNG.

```html
<link rel="icon" type="image/svg+xml" href="favicon.svg" />
<link rel="apple-touch-icon" href="apple-touch-icon.png" />
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png" />
```

Leave out the last line if older Safari doesn't matter to you.

**Note:** The results below are currently limited to a localhost test on a Mac. More tests are needed on real devices and Windows machines; see [Contributing results](#contributing-results).

## Beyond the minimum

- **Web app installation.** If people can install your site as an app or add it to the Dock, add a web app manifest with 192×192 and 512×512 icons. Every tested browser that can install web apps took the icon from the manifest.
- **Home Screen.** The 180 Apple touch icon is also what iPhones use on the Home Screen.

### Optional extras

- **`/favicon.ico`.** Safari and Firefox both requested `/favicon.ico` at the site root, even though no page linked it. Add one if missing-file errors in your logs bother you, or for older software that looks there; otherwise, `.ico` files no longer appear to be used.
- **Dark mode.** You can style an SVG favicon for dark mode with a `prefers-color-scheme` media query. Chrome and Firefox follow it; Safari currently doesn't.
- **Other sizes.** The other PNGs in this set (16, 48, 64, and so on) exist to test what browsers choose. Apart from the 228, which Safari used when no Apple touch icon was linked, none of them appeared in the December 2026 tests.

There is no fixed set of sizes that guarantees a particular icon in every browser surface. The recommendations above are a practical baseline, not a promise about what each browser will select.

## What current documentation says

Checked December 8, 2026. This is documented or reported behavior, not the result of a test run. Bug reports describe what their authors observed and may change.

- **How browsers choose.** The HTML standard and MDN say browsers pick among `rel="icon"` links using their `media`, `type`, and `sizes` attributes, and use the last one when several are equally suitable. They don't say how much weight each attribute gets, so browsers differ.
- **Safari and SVG.** Safari 26.0 (September 2025) added SVG icons and `data:` URL icons. Apple's announcement says SVG icons work everywhere Safari shows an icon, including tabs, bookmarks, and Favorites.
- **Safari ignores dark mode inside SVG favicons.** A `prefers-color-scheme` media query inside an SVG favicon has no effect in Safari 26 ([WebKit bug 309949](https://bugs.webkit.org/show_bug.cgi?id=309949), confirmed, still open). Chrome and Firefox do switch. `squicon-svg.svg` uses such a query, so expect the light-mode color in Safari.
- **Safari may not follow `sizes`.** An open WebKit report ([bug 315573](https://bugs.webkit.org/show_bug.cgi?id=315573)) says Safari prefers an ICO file over PNG or SVG and takes the largest image inside it. It also says WebKit reads only the first size in a `sizes` list such as `sizes="16x16 32x32"`. The report's author made these claims; WebKit hasn't fixed or confirmed all of them.
- **Apple Home Screen.** 180×180 is still the standard `apple-touch-icon` size: a 60-point icon at the iPhone's @3x scale. The same WebKit report says iOS still picks 120×120 and iPadOS 152×152 when those sizes are also offered, which matches the [historical results](historical-notes.md).
- **Safari Add to Dock (macOS).** Web apps added to the Dock take their icon from the web app manifest. The WebKit report says Safari 26 picks a 512×512 manifest icon over a larger one.
- **Chromium browsers (Chrome, Brave, Vivaldi, Edge).** Google, Brave, Vivaldi, and Microsoft publish no rules for which size appears in tabs, bookmarks, or new-tab pages. Third-party guides disagree, so the test kit below is one way to find out.

## Test on your site

If you want to try for yourself, download the code and upload it to your site.

You'll need to:

1. Update your `<head>` with the contents of the `favicon.html` file.
2. Save the squicons on your site (an `/image/` folder works well).
3. Update the `<link href>` in the HTML, browserconfig.xml, and site.webmanifest files to point to wherever you saved the squicons.
4. Upload them to your server and test away.

## Run the test kit (macOS)

The `test/` folder runs the tests on your own machine, with no web server to set up. You need Python 3, which macOS provides.

1. From the repository folder, run `python3 test/serve.py`. It prints a set of `localhost` addresses for Safari, Chrome, Brave, Vivaldi, Edge, and Firefox. To list only some browsers, name them: `python3 test/serve.py Safari Chrome`.
2. Open each browser's addresses in that browser only. Each address is one variant of the icon markup:
   - **full:** everything in `favicon.html`
   - **no-svg:** the same without the SVG
   - **no-apple:** the same without the `apple-touch-icon` links
   - **baseline:** the set recommended above
3. The page lists where to look in that browser: tab, bookmarks, history, new-tab page, installed app, and so on. Each PNG shows its own size, so write down the number you see, or `SVG`, `generic`, `screenshot`, `not shown`, or `n/a`. Then press **Save results**.
4. Each page also lists the icon files that browser downloaded. Downloading a file doesn't mean the browser displayed it, but the list helps when an icon is too small to read.
5. When you're done, copy the Markdown under **All results as Markdown** and use it to update the results below.

Each browser and variant has its own port, so cached icons from one test don't carry over to the next. The server only accepts connections from your own Mac. Results are saved to `test/results/results.json` and the download log to `test/results/requests.csv`. Git ignores both files.

If you re-test the same browser and variant, delete the bookmark, shortcut, or installed app first. Browsers keep favicons in their own databases even when the server says not to cache them. Deleting the page's history isn't always enough: Chrome and Safari both reused stored icons in a second run. For a completely fresh test, use a new browser profile, or change `BASE_PORT` in `test/serve.py` so every address is new.

## Contributing results

Results from Windows, Linux, iOS, iPadOS, Android, and Opera are especially welcome, as are retests of the browsers below. To send yours, open a [Test results issue](https://github.com/tjameswhite/favicon/issues/new?template=test-results.yml). Paste the Markdown from **All results as Markdown** unchanged, or, if you tested on your own site, a table of where you looked and which icon you saw. Include the exact browser and operating system versions, and clear stored icons or use a fresh profile before testing.

For more on testing, changing the test kit, and sending pull requests, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Test results: December 2026, macOS

Tested on macOS 27.0.1:

- Safari 27.0.1
- Chrome 158.0.8127.108
- Brave 1.100.62
- Vivaldi 8.3.4191.52
- Edge 158.0.4370.61
- Firefox 162.0

Opera, iOS, Android, and Windows weren't tested this time; for those, see the [historical results](historical-notes.md).

Each cell gives the icon shown: its pixel size, `SVG`, `generic` (the browser's placeholder icon), `letter` (a tile showing the site's first letter), `not shown`, or `n/a` (the browser has no such place). A dash means the place wasn't tested.

### With every icon in `favicon.html` (full)

| Where                                    | Safari | Chrome | Brave | Vivaldi   | Edge | Firefox |
| ---------------------------------------- | ------ | ------ | ----- | --------- | ---- | ------- |
| Tab                                      | SVG    | SVG    | SVG   | SVG       | SVG  | SVG     |
| Pinned tab                               | SVG    | SVG    | -     | -         | -    | SVG     |
| Bookmarks bar                            | -      | SVG    | SVG   | SVG       | SVG  | generic |
| Bookmarks list (Safari sidebar, manager) | 180    | SVG    | SVG   | SVG       | SVG  | generic |
| History                                  | SVG    | SVG    | SVG   | not shown | SVG  | generic |
| New tab (Safari: Start Page Favorites)   | 180    | SVG    | SVG   | SVG       | SVG  | letter  |
| Reading List                             | 180    | -      | -     | SVG       | -    | n/a     |
| Sidebar or vertical tabs                 | -      | n/a    | SVG   | n/a       | SVG  | n/a     |
| Installed web app (Dock)                 | 192    | 512    | 512   | 192       | 192  | n/a     |

### Without the SVG (no-svg)

| Where                                    | Safari | Chrome | Brave | Vivaldi   | Edge | Firefox |
| ---------------------------------------- | ------ | ------ | ----- | --------- | ---- | ------- |
| Tab                                      | 32     | 32     | 32    | 32        | 32   | 32      |
| Pinned tab                               | 32     | -      | -     | -         | -    | 32      |
| Bookmarks bar                            | -      | 32     | 32    | generic   | 32   | generic |
| Bookmarks list (Safari sidebar, manager) | 180    | 32     | 32    | generic   | 32   | generic |
| History                                  | 32     | 32     | 32    | not shown | 32   | generic |
| New tab (Safari: Start Page Favorites)   | 180    | 32     | 32    | generic   | 32   | letter  |
| Reading List                             | 180\*  | -      | -     | -         | -    | n/a     |
| Sidebar or vertical tabs                 | -      | n/a    | 32    | generic   | 32   | n/a     |
| Installed web app (Dock)                 | 192    | 512    | 512   | 192       | 192  | n/a     |

\* Safari shows the 180 icon in the Reading List, with the 32 icon next to the link.

### Without the Apple touch icons (no-apple) and with the recommended set (baseline)

All six browsers showed the same icons with the recommended set as in the full-set table. The Chromium browsers (Chrome, Brave, Vivaldi, Edge) and Firefox did too without the Apple touch icons, although Firefox's new tab Shortcut sometimes showed the SVG instead of a letter tile.

Without the Apple touch icons, Safari's Start Page Favorites, Reading List, and bookmarks sidebar used the 228 icon, the largest `rel="icon"` PNG. The bookmarks sidebar also showed the SVG next to the link.

### What the results show

- **SVG wins for small icons.** All six browsers used the SVG in tabs whenever it was offered. Safari, Chrome, Brave, and Edge also used it in history, and the Chromium browsers used it for bookmarks and on the new tab page.
- **Without the SVG, 32 is the PNG that shows.** The 16 icon didn't appear anywhere, although Safari downloaded it.
- **Safari's larger icons come from the Apple touch icon.** The bookmarks sidebar, Start Page Favorites, and Reading List used the 180 Apple touch icon, with or without the SVG. With no touch icon at all, Safari fell back to the largest `rel="icon"` PNG (228).
- **The Chromium browsers fetch very little.** The download log shows each one fetching only the SVG (or the 32 PNG when there was no SVG) plus the manifest's 192 icon, and in most runs its 512 icon. Vivaldi never fetched the 512. None of them downloaded the Apple touch icons or the other PNG sizes.
- **Safari downloads nearly everything.** It fetched every linked icon size. It also tried `/favicon.ico`, `/apple-touch-icon.png`, and `/apple-touch-icon-precomposed.png` at the site root, even though those aren't linked.
- **Installed apps use only the manifest icons.** Safari's Add to Dock, Vivaldi, and Edge showed 192, while Chrome and Brave showed 512. Edge downloaded the 512 too but displayed the 192.
- **Vivaldi needs the SVG.** Without it, Vivaldi showed its generic icon in bookmarks, Speed Dial, and panels, even though it downloaded the 32 PNG several times. Vivaldi's history page showed no site icons in any variant.
- **Firefox shows its own icons outside tabs.** Firefox used the SVG, or the 32 PNG without it, in tabs and pinned tabs. Its bookmarks toolbar, bookmarks sidebar, and history showed the generic icon in every variant, and its new tab Shortcuts showed a letter tile. Firefox still downloaded the largest icon for those places: the 228 PNG, or the 180 Apple touch icon when 228 wasn't linked. These results may come from testing on `localhost` with caching turned off, so check them on a real site before relying on them. Firefox can't install web apps on macOS.
- **Safari's Frequently Visited section showed no icon for the test page** in any variant, so it isn't in the tables.

## In short

Use an SVG favicon and a 180×180 Apple touch icon, plus a 32×32 PNG for Safari before 26. See the [TL;DR](#tldr) for the markup.

## Sources

- Current compatibility data checked December 8, 2026:
  - [Can I Use: PNG favicons](https://caniuse.com/link-icon-png)
  - [Can I Use: SVG favicons](https://caniuse.com/link-icon-svg)
- Release notes and bug reports checked December 8, 2026:
  - [Safari 26.0 release notes](https://developer.apple.com/documentation/safari-release-notes/safari-26-release-notes)
  - [WebKit: Safari 26 features (WWDC25)](https://webkit.org/?p=16993)
  - [WebKit bug 309949: SVG favicons ignore media queries](https://bugs.webkit.org/show_bug.cgi?id=309949)
  - [WebKit bug 315573: favicon, touch icon, and manifest icon selection](https://bugs.webkit.org/show_bug.cgi?id=315573)
  - [MDN: `rel="icon"`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel#icon)
  - [RealFaviconGenerator: Is the Apple touch icon still 180×180?](https://realfavicongenerator.net/blog/apple-touch-icon-is-180x180-pixels-but-is-that-still-true)
- Standards and platform guidance:
  - [WHATWG HTML Standard: icon link type](https://html.spec.whatwg.org/multipage/links.html#rel-icon)
  - [MDN: web app manifest icons](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/icons)
  - [Apple: Configuring Web Applications](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html)
- [RealFaviconGenerator compatibility guide](https://realfavicongenerator.net/favicon_compatibility)
- [Favicon cheat sheet](https://github.com/audreyfeldroy/favicon-cheat-sheet)
