# Kurt Cannon professional website

Static GitHub Pages site for Kurt Cannon. The intended custom domain is https://kurtcannon.com. The independent Kurtesy Games website and its repository are separate.

## Pages

- `/`. professional introduction and navigation
- `/portfolio/`. QA experience, case studies, professional development and resume
- `/portfolio/resume.html`. web resume and downloadable PDF
- `/services/`. proposed service categories and deliverables, with pricing awaiting approval
- `/book/`. appointment information, with online booking inactive
- `/contact/`. email options by inquiry type and professional profiles

Old resume and case study URLs redirect to their new locations. The site uses relative links so it can also be previewed under a local or GitHub Pages project path. Canonical URLs and the sitemap use the intended custom domain.

## Preview and checks

Run `python3 -m http.server 8000` from this directory, then open http://localhost:8000. Run `python3 tests/smoke_check.py`, `python3 tests/site_routes_check.py` and `python3 tests/contact_links_check.py` for static checks.

The public resume PDF is generated from `portfolio/resume.html` with `python3 build_resume.py`. Rebuild it after changing resume content or contact details.

## Release and domain setup

This repository publishes from the `main` branch root. Review the expanded site before deploying. The local `CNAME` file identifies `kurtcannon.com` for GitHub Pages. Confirm the custom domain in the repository's Pages settings after deployment.

1. Verify domain ownership in GitHub Pages if it has not already been verified.
2. Review existing Cloudflare DNS records and preserve mail and other unrelated records. Point apex A records to the GitHub Pages addresses listed in the official documentation. Optional AAAA records are also documented there. Start with DNS only while GitHub provisions its certificate.
3. If using `www`, add a CNAME to `kurtcannon4.github.io` and confirm the intended redirect.
4. Wait for GitHub Pages to report the DNS check and certificate ready, then enable Enforce HTTPS. Verify the apex, direct page URLs, redirects and mobile navigation over HTTPS.

Official guidance https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https

## Content awaiting approval

Service prices, package scope, a possible free introductory consultation and any Calendly integration remain unapproved. Add verified TestGorilla and OpenAI Academy credentials when their titles and evidence are available. The contact page routes professional, general, freelance QA, local tech help and product support inquiries to their respective domain email addresses. The site also retains LinkedIn and GitHub links. Email infrastructure is managed separately.
