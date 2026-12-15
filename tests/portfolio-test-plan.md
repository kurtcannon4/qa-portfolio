# Portfolio test plan

## Scope

Verify the static site pages, their navigation, responsive behavior, accessibility basics, and readiness for a GitHub Pages project path.

## Automated checks

The offline smoke checker verifies that every HTML page has a document title, language, main landmark, page heading, description, valid internal file or fragment links, stylesheet references, and safe attributes on external links. It also checks for image alt text and the intentional absence of personal email and phone details.

## Manual checks

- Open the home page, both project pages, and every in-page anchor in current Chrome, Safari, and Firefox.
- Confirm at viewport widths around 375 px, 768 px, and 1280 px that text is readable, cards do not overflow, and navigation remains usable.
- Use only the keyboard to reach all links and controls. Confirm the skip link, focus indicator, and mobile navigation state are clear.
- Check the pages with VoiceOver or another screen reader for landmark order, heading order, link names, and status labels.
- Enable reduced motion and confirm smooth scrolling and hover transitions are suppressed.
- Verify color contrast for body text, muted copy, badges, focus states, and buttons with a contrast checker.
- Verify all relative links and page refreshes under the GitHub Pages project path.
- Before connecting the custom domain, verify transfer status and confirm current GitHub Pages and Cloudflare DNS values.

## Current status

- The local smoke checker had previously been reported as passing for three HTML pages. It was not rerun for this publication.
- The live landing page and Penguzzle and HushDraw case-study pages were confirmed available on December 15, 2026.
- Manual cross-browser, mobile viewport, contrast, keyboard-only, and assistive-technology checks remain pending.
- The custom domain and DNS remain unconfigured pending transfer verification and Kurt's approval.
