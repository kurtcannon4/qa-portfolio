# Kurt Cannon QA Portfolio

A standalone, static portfolio for Kurt Cannon's QA work. This is a new local project and does not modify the existing Kurtesy Games website or any other GitHub repository.

## Run locally

From this directory, run:

```sh
python3 -m http.server 8000
```

Then open `http://localhost:8000`. The site has no build step, runtime package, or paid dependency. CSS uses system fonts and relative links so it can run under a GitHub Pages project path.

## Project contents

- `index.html`: portfolio landing page and professional experience summary.
- `resume.html`: web-friendly resume using the verified November 2026 resume.
- `projects/penguzzle.html`: proposed test scope for the independent daily puzzle app.
- `projects/hushdraw.html`: proposed test scope for the pass-the-phone secret draw app.
- `tests/`: an offline smoke checker and a manual test plan for the portfolio itself.

The app case studies are proposals. They do not claim tests were executed or defects were found. The professional example is an anonymized summary of experience listed in Kurt's November 2026 resume.

## Accessibility and responsive behavior

The pages use semantic landmarks, a skip link, visible keyboard focus, a labeled navigation region, reduced-motion support, and responsive layout breakpoints. The landing-page navigation can be toggled by keyboard on small screens.

## Privacy and publishing status

This local draft intentionally omits Kurt's phone number, personal email, and resume PDF. The web-friendly resume is included. Add a downloadable PDF only after Kurt reviews and approves the personal details it contains for public release. LinkedIn and GitHub are public professional links.

No GitHub repository has been created or changed. No domain or DNS setting has been changed. Once the site is reviewed and public-repository approval is given, it can be published as a separate GitHub Pages project. The existing `kurtcannon4.github.io` repository is the Kurtesy Games studio site and must remain untouched.

## Verification

Run the local smoke checks with:

```sh
python3 tests/smoke_check.py
```

See `tests/portfolio-test-plan.md` for the manual verification checklist and current test status.
