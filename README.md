# SSA portfolio
Open index.html for English, kk.html for Kazakh or ru.html for Russian. Use the header to switch languages or themes. Extract the entire ZIP before opening a page. No installation is required to view the site. To change content, edit tools/build_pages.py and run `python tools/build_pages.py`.
For local HTTP testing run python -m http.server 8000 in this folder and open http://localhost:8000.
For a future authorised release, publish the three HTML files and assets directory together (or the dist/ folder after npm run build).
The owner supplied the portrait, biographical information and professional profile links. The photographer was not identified. Project galleries use owner-supplied interface screenshots. Identifying names and individual scores are masked in MiniLMS images. Display and body fonts are Unbounded and Manrope (SIL Open Font License) loaded from Google Fonts, with local Noto Sans (assets/fonts/LICENSE.txt) as the fallback that also guarantees Kazakh letters. Coursework images are external illustrations supplied by the owner (sources listed under Image sources); interest illustrations are inline line drawings. Seven certificate images are 2000 px renders of the owner's original PDFs. Two separate issuances cover the same resume course.

## Design decisions
- Separate static language pages (index.html, kk.html, ru.html) are an intentional design choice, kept so the site stays plain static files suitable for InfinityFree.
- The saved language is restored when the main entry page is opened again.
- Switching language while inside the Projects section keeps the visitor in the Projects section.

## Acceptance criteria (Iteration 1)

### Language
- AC-01: Given the English page is open, When the visitor selects ҚАЗ or РУС, Then the same page content opens in Kazakh or Russian with all visible text translated.
- AC-02: Given any page and any scroll position, When the visitor switches language while the Projects section is in view, Then the new page opens scrolled to the Projects section.
- AC-03: Given the visitor selects Kazakh or Russian, When they leave the site and later open the main entry page again, Then the site redirects to the saved language page.
- AC-04: Given a first-time visitor with no saved language, When any page loads, Then no redirect happens and the page stays in its own language.
- AC-05: Given private browsing or blocked storage, When any page loads, Then the page renders normally without preference persistence.

### Theme
- AC-06: Given the light theme is active, When the visitor presses the theme button, Then all colors switch to the dark theme and the button reports its pressed state.
- AC-07: Given a chosen theme, When the visitor closes and reopens the site, Then the saved theme is restored automatically.
- AC-08: Given the dark theme, When the portrait and certificate pages are viewed, Then images remain clearly visible with no unreadable captions.

### Mobile menu
- AC-09: Given a viewport 900px wide or narrower, When the visitor presses the menu button, Then the section links appear and the button reports expanded.
- AC-10: Given the menu is open, When the visitor presses the menu button again, presses Escape, clicks outside the header, or selects a section, Then the menu closes and focus moves to the menu button after Escape.
- AC-11: Given a keyboard user, When they tab through the header, Then the menu button, language links and theme button are reachable in order with a visible focus outline.
- AC-12: Given the menu is open, When the visitor selects a section link, Then the page scrolls to that section and the menu closes.

### Content and images
- AC-13: Given any language page, When it is opened, Then the portrait loads and shows the owner's name in the hero.
- AC-14: Given the Certificates section, When it is opened, Then all seven certificate images (course-1.jpg through course-7.jpg) load.
- AC-15: Given the Contact section, When it is opened, Then the approved university email, GitHub and LinkedIn links are present.
- AC-16: Given a 360px-wide viewport, When any page is opened, Then no horizontal scrolling appears in any section.

### Build and hosting
- AC-17: Given the project source, When the production build runs, Then the output contains index.html, kk.html, ru.html, the stylesheet, the UI script, the portrait and all seven certificate images with relative paths.
- AC-18: Given the built output, When its files are opened over plain static hosting without a server runtime, Then all pages, styles, scripts and images work.

## Iteration 2 (changes after the first review)
- New visual identity (sky-and-gold palette, Unbounded + Manrope), full-screen hero so Projects starts below the first screen, animated data-line in the hero (disabled under reduced motion).
- Education block with a placeholder KBTU mark, full faculty/programme names in all three languages, school and robotics cards, abstract illustrations instead of photos.
- Short role line, attributed quotation, longer About block, skills groups, five concrete goals, email assembled by JavaScript, privacy statement kept (required by the brief).
- Pages are generated from one content table (tools/build_pages.py) so the three languages stay identical.

### Added acceptance criteria
- AC-19: Given a desktop viewport, When any page loads, Then the hero fills the first screen and the Projects heading is not visible without scrolling.
- AC-20: Given any page, When the Contact section is read, Then the email link opens a mail client with s_serikova@kbtu.kz.
- AC-21: Given the Certificates section, When it is opened, Then all seven frames have the same size and show no added dates.
- AC-22: Given a project card, When it is clicked, Then a gallery with its interface screenshots opens and Escape closes it.

### Iteration 2b
- Portrait replaced with the owner's new photo; official KBTU logo (assets/kbtu-logo.png) supplied by the owner.
- Coursework illustrations are owner-supplied images found online (assets/courses/); their sources are listed under Image sources below.
- Certificates and course images open enlarged in the dialog (Escape closes). Certificate images are 2000px renders of the original PDFs.
- Contact: one Outlook button opens a new message to the KBTU address; the address is assembled in JavaScript.
- Privacy statement kept: the brief lists it under required website content.

## Image sources (external items)
Supplied by the owner; used as coursework illustrations. Rights belong to their owners and are used for non-commercial study portfolio purposes only. Replace any image on request.
| File | Source |
|---|---|
| assets/courses/enterprise-architecture.png | https://www.ringcentral.com/us/en/blog/what-is-enterprise-architecture-ea/ |
| assets/courses/business-is.png | Screenshot from https://www.youtube.com/watch?v=mfF3WaNpWOc |
| assets/courses/databases.png | https://www.magnific.com/vectors/databases |
| assets/courses/web-development.png | https://universaldatasystems.org/product/uds-web-development/ |
| assets/courses/ethical-design.png | https://uxdesign.cc/guiding-the-future-of-ethical-design-796e7cc3c9b1 |
| assets/kbtu-logo.png | https://ubt.zerdeli.app/universities/67?lang=ru (KBTU logo; the university owns the mark) |
| assets/portrait.jpg | Owner's own photograph |

## Iteration 3 (after the Bolt agentic review)
Accepted: generator made compatible with Python versions below 3.12 (f-string quotes); `.zoom` background follows the theme; header height variable is measured and used; narrow-screen portrait width no longer depends on viewport height; hero data line is lowered to opacity .18 on screens under 900px and the text sits above it.
Corrected: Bolt reported a sticky-header problem, but the header height is fixed at 64px in CSS; only the unused `--header-height` variable was real, so it was renamed and wired up rather than treated as a bug.
Rejected: the `aria-pressed` flash-of-state finding, which Bolt listed and then reported as correct itself.
Clean-up: removed the unused React/TypeScript/Tailwind/Supabase starter files and packages (Vite is kept only to run the Bolt preview), the stale `backup-starter-index.html`, and the default `bolt.new` social image tags added on import; own Open Graph tags (without an external image) are now generated for all three languages.

## Licence and reuse
- Code and text: © 2026 Shugyla Serikova. Submitted as KBTU Software Engineering coursework (TSIS #01); no open-source licence is granted.
- Fonts: Unbounded and Manrope (SIL Open Font License 1.1, Google Fonts); Noto Sans local fallback (SIL Open Font License 1.1, see assets/fonts/LICENSE.txt).
- No CSS framework or JavaScript library is bundled. Vite is a development dependency only (MIT licence).
- Portrait, certificates and project screenshots belong to the owner. External coursework images and the KBTU logo belong to their owners (see Image sources) and are used for a non-commercial study portfolio; any of them will be replaced on request.
