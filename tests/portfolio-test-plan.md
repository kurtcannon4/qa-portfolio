# Portfolio test plan

## Scope

Verify the static site pages, their navigation, responsive behavior, accessibility basics, and readiness for a GitHub Pages project path.

## Automated checks

The offline smoke checker verifies that every HTML page has a document title, language, main landmark, page heading, description, valid internal file or fragment links, stylesheet references, and safe attributes on external links. It also checks for image alt text and the intentional absence of personal email and phone details.

## Manual checks before release

- Open the home page, both project pages, and every in-page anchor in current Chrome, Safari, and Firefox.
- Confirm at viewport widths around 375 px, 768 px, and 1280 px that text is readable, cards do not overflow, and navigation remains usable.
- Use only the keyboard to reach all links and controls. Confirm the skip link, focus indicator, and mobile navigation state are clear.
- Check the pages with VoiceOver or another screen reader for landmark order, heading order, link names, and status labels.
- Enable reduced motion and confirm smooth scrolling and hover transitions are suppressed.
- Verify color contrast for body text, muted copy, badges, focus states, and buttons with a contrast checker.
- When deployed under a repository path, verify all relative page and stylesheet links resolve and refresh works on project pages.
- Before connecting [31mkurtcannon.com[0m, verify the domain transfer is complete and confirm the required GitHub Pages and Cloudflare DNS values from their official dashboards.

## Current status

- Automated smoke checks were previously reported as passed for all three HTML pages. They have not been rerun during publishing.
- Local HTTP preview could not be verified because loopback access was blocked in the sandbox.
- Manual cross-browser and assistive-technology checks: pending.
- Live GitHub Pages verification: pending publication approval.
- Custom domain and DNS: pending domain transfer and separate user approval.
