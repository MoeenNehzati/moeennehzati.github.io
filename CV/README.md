# One CV source, all application variants

Run `make -C CV` from the repository root to regenerate the public CV and all application variants. Run `make -C CV full-time-cv-genetics` (or another output name without `.pdf`) to rebuild just one. PDFs are written under `CV/_build/` and are not committed.

Every profile, including the general CV, has a `full-time-` version with expected graduation in **Spring 2027** and a `part-time-` version with graduation in **2028**. These prefixes distinguish application versions; they do not describe enrollment status. Only prefixed outputs are generated. The website serves `part-time-cv.pdf`.

## Edit content once

- `CV/cv.tex`: education, experience, skills, contact details, references, and the general layout.
- `_bibliography/papers.bib`: papers and software, including descriptions, links, dates, authors, and publication status.
- `CV/profiles.tex`: presentation rules only: section order, interest order, and which existing entries come first.

The default `cv.tex` remains the website entry point. The four two-line `cv-*.tex` files select a profile and load that same source; never copy CV content into them. The Makefile builds both graduation variants from those same entry points, overriding only the graduation year and note for full-time applications.

## New papers and repositories

Add each paper or software project once to `papers.bib`, just as for the website. All profiles include new entries automatically. Papers need the existing `published`, `preprint`, or `work-in-progress` keyword; software uses `@software`. The current profile priorities are not inclusion lists: unlisted new entries still appear, using the normal bibliography sorting after prioritized entries within their category. Update priorities only if a new item deserves earlier placement. Publication-status groups are preserved.

A GitHub repository is not imported merely because it exists: register it once in the shared bibliography. This avoids listing unfinished or irrelevant repositories automatically.

These profiles retain the existing prose and all papers/projects. Any later contribution explanations should be edited in the shared source. Content edits can change page count; review generated PDFs before applying. On pushes and pull requests covered by the deployment workflow (including bibliography and CV changes), CI regenerates every CV and saves the PDFs in a downloadable `cvs` artifact on the workflow run. Only the general part-time CV is published on the website. `_config.yml` explicitly excludes application CV entry points, profiles, documentation, build/check tooling, and generated `cv-*`, `full-time-*`, and `part-time-*` outputs from the published site, with `CV/_build/part-time-cv.pdf` explicitly included as the sole exception. These exclusions also apply when building the site locally after generating every CV. Repository files and workflow artifacts remain accessible to those with repository access; this is a website publishing exclusion, not private storage.

| Full-time output (Spring 2027) | Part-time output (2028) | Emphasis |
| --- | --- | --- |
| `full-time-cv.pdf` | `part-time-cv.pdf` | General CV (part-time version on website) |
| `full-time-cv-ml.pdf` | `part-time-cv-ml.pdf` | Mathematical ML / optimization |
| `full-time-cv-econ-ai.pdf` | `part-time-cv-econ-ai.pdf` | Economics / AI |
| `full-time-cv-genetics.pdf` | `part-time-cv-genetics.pdf` | Statistical genetics / scientific computing |
| `full-time-cv-quant.pdf` | `part-time-cv-quant.pdf` | Quantitative research |

## Verify automatic inclusion

Run `python3 CV/check_profiles.py` from the repository root. It builds all 10 outputs in a temporary copy with an extra paper and software project, checks that both appear exactly once, verifies graduation dates and prefixed filenames, and checks that all outputs retain the same bibliography entries. It does not modify your real bibliography.
