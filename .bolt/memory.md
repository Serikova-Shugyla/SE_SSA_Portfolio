# Project memory

## Product intent & audience

- Trilingual (English, Kazakh, Russian) personal portfolio for internship applications
- Showcases academic background, data analysis skills, projects, courses, and certificates
- Target host: InfinityFree as static files (no database, no GitHub API connection, no deployment automation)

## Brand personality & voice

- Professional, academic-leaning tone across three languages
- Concise project role descriptions; factual course and certificate listings
- Author's approved contact channels only: GitHub and LinkedIn

## Visual design & UX direction

- Three separate static HTML pages per language (`index.html` EN, `kk.html` KZ, `ru.html` RU) — intentional design choice, not single-page i18n
- Light/dark theme with persistence; portrait and seven certificate images must load in both themes
- Accessible collapsible mobile menu: keyboard-operable, closes on Escape and after section selection; language and theme controls remain easy to find
- Language switch from Projects section must keep the user in Projects
- Mobile breakpoint ~900px for menu toggle
- Shared assets: `assets/style.css`, `assets/ui.js`; relative paths required for InfinityFree subfolder hosting
- Existing prototype HTML/CSS/JS is the source of truth; not a React component app despite vite-react scaffold

## Decisions, constraints & rationale

- `index.html` replaced Bolt starter with real portfolio; backups kept: `backup-starter-index.html` and `index copy.html` (untouched original)
- `vite.config.ts` configured for three-page build with relative paths and a copy step for the classic (non-module) `ui.js` into `dist`
- Language persistence implemented via localStorage restore on entry page load
- 18 acceptance criteria with stable IDs AC-01…AC-18 recorded in `README.md`; separate static language pages documented as intentional
- No new UI/icon/theme packages; uses Tailwind CSS, lucide-react, `@/` alias per `.bolt/prompt`
- No visual click-through verified (no browser in environment); build success and file presence verified via output folder listing

## Open questions & assumptions

- Manual testing still required: language persistence after clearing storage, section-preserving language switch, mobile menu keyboard behavior, theme toggle + image rendering in both themes
- Not yet deployed; upload to InfinityFree is a manual user action
- If prototype files diverge in the future, confirm whether HTML/CSS/JS or any React version becomes source of truth