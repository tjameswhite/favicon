# Contributing to squicons

Thanks for helping. Squicons exists to find out which favicon each browser actually shows, so every new test result makes the README more useful.

## Ways to contribute

- **Test results.** These help the most right now. The README's results come from one Mac on `localhost`; results from Windows, Linux, iOS, iPadOS, Android, and Opera are especially welcome, as are retests of the browsers already listed.
- **Fixes.** Corrections to the README, the historical notes, or the test kit. Use the [Bug report](https://github.com/tjameswhite/favicon/issues/new?template=bug_report.yml) template, or open a pull request.
- **New tests.** New test variants, icon sizes, or places to check in a browser. Open a [Suggestion](https://github.com/tjameswhite/favicon/issues/new?template=feature_request.yml) first so we can agree on what question it answers.

## Contributing test results

### Run a test

Use one of these:

- **The local test kit (macOS).** Run `python3 test/serve.py` from the repository folder and follow [Run the test kit (macOS)](README.md#run-the-test-kit-macos).
- **Your own site.** Upload the squicons and markup as described in [Test on your site](README.md#test-on-your-site). This is the only option for phones, tablets, and other machines that can't reach the kit on your Mac.

### Avoid stale icons

Browsers keep favicons in their own databases, even when the server says not to cache them. Before each test:

- Delete any bookmarks, shortcuts, history entries, and installed apps for the test address. Deleting history alone isn't always enough: Chrome and Safari both reused stored icons in a second run.
- For a completely fresh test, use a new browser profile. With the test kit, you can also change `BASE_PORT` in `test/serve.py` so every address is new.

### Record what you tested

- The exact browser version, from the browser's About page
- The exact operating system version, not just its name
- The device: computer model, phone, or tablet
- The test date
- Which variants you tested (full, no-svg, no-apple, baseline), or your own markup

For each place you checked, record the icon you saw: its pixel size, `SVG`, `generic`, `letter`, `not shown`, or `n/a`. Screenshots help when an icon is too small to read.

### Send your results

Open a [Test results issue](https://github.com/tjameswhite/favicon/issues/new?template=test-results.yml). If you used the test kit, paste the Markdown from **All results as Markdown** unchanged, along with the **Files requested** list. The maintainer adds the results to the README.

## Changing the test kit

The kit is two files: `test/serve.py`, a small server, and `test/page.html`, the checklist page it serves.

- **Keep `serve.py` dependency-free.** It uses only the Python standard library, so anyone with Python 3 can run it without installing anything. Don't add third-party packages.
- **Keep it local.** The server listens only on `127.0.0.1`. Don't change it to listen on other addresses.
- **Keep caching off.** The server sends no-cache headers so icons from one run don't carry over to the next. Each browser and variant gets its own port for the same reason.

### Add a browser

1. Add the browser's name to the end of `BROWSERS` in `test/serve.py`. Each browser's ports are based on its position in the list, so adding to the end keeps every existing address the same.
2. In `test/page.html`, give the page a checklist for the new browser:
   - **A Chromium-based browser** (like Chrome, Brave, Vivaldi, and Edge) uses the shared `_chromium` checklist. Add an entry to `CHROMIUM_NEWTAB` that explains how to get the page onto that browser's new tab page.
   - **Any other browser** needs its own entry in `CONTEXTS`, like the ones for Safari and Firefox. Each row is `[key, label, how to check]`. Reuse existing keys (`tab`, `pinned`, `history`, `newtab`, and so on) where the place is the same, so results line up across browsers in the Markdown output.
3. Run `python3 test/serve.py <Browser>`, open the printed addresses, and check that the checklist appears and **Save results** works.
4. Update the browser list in [Run the test kit (macOS)](README.md#run-the-test-kit-macos).

## Documentation style

The README follows these conventions; please keep to them:

- US spelling
- A comma before "and" in lists of three or more items (the serial comma)
- Sentence-case headings
- Test results kept separate from documented behavior. Results go under a "Test results" heading with the date, platform, and versions; what vendors, standards, and bug reports say goes under "What current documentation says."
- Every claim backed by a test result or a linked source. If a source says something you haven't tested, say so.

## Commits and pull requests

- Write commit messages in [Conventional Commits](https://www.conventionalcommits.org/) style: `feat:`, `fix:`, `docs:`, and so on, with an optional scope such as `feat(test):`.
- Keep each pull request to one topic. A results update and a test kit change should be separate pull requests.
- Open pull requests against `main`, and link the issue they close (for example, `Closes #11`).

## Code of conduct

The project hasn't adopted a formal code of conduct yet. Until it does, be kind and assume good intent: people are volunteering their time.
