# Kurt Cannon QA Portfolio

A standalone static QA portfolio for Kurt Cannon. It lives in the separate public repository [kurtcannon4/qa-portfolio](https://github.com/kurtcannon4/qa-portfolio), leaving all other GitHub projects untouched.

## Live site

[View the QA portfolio](https://kurtesygames.com/qa-portfolio/)

GitHub Pages deploys from the `main` branch root. The site has no build step, runtime package, or paid dependency. Relative links support the GitHub Pages project path.

## Project contents

- `index.html`: portfolio landing page and professional experience summary.
- `resume.html`: web-friendly resume based on the November 2026 resume.
- `projects/`: proposed Penguzzle and HushDraw test scopes. These do not claim tests were executed or defects were found.
- `tests/`: offline smoke checker and manual verification plan.

The professional example is an anonymized summary of work described in Kurt's resume. The public site omits phone, personal email, and a downloadable resume PDF.

## Run locally

From the repository directory, run:

```sh
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Verification and domain

The site was published to GitHub Pages on December 15, 2026. The live landing page and both project case-study pages were confirmed available. Further manual cross-browser and assistive-technology checks remain pending.

The custom domain `kurtcannon.com` is not connected. DNS will be configured after the transfer is verified and Kurt approves that separate change.
