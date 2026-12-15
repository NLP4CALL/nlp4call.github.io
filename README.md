# NLP4CALL website

Source of https://nlp4call.github.io/ (Jekyll site, published with GitHub Pages).

## Where to edit

| What | File |
| --- | --- |
| This year's page (dates, speakers, program, organizers, contact) | `_includes/editions/<year>.md` |
| List of editions; the top entry is what `/current/` shows | `_data/editions.yml` |
| Left-hand menu | `_data/navigation.yml` |
| About page | `_pages/about.md` |
| Home page text | `_includes/other_info/index.md` |
| News items | `_posts/YYYY-MM-DD-title.md` |

Pages are written in Markdown: `## Heading`, `- bullet`, `**bold**`, `[text](https://link)`.

## Adding a new edition

1. Add the new year at the top of `_data/editions.yml` (use `proceedings_url: None` until proceedings are out).
2. Create `_includes/editions/<year>.md` (copy the previous year as a starting point).
3. Run `python generate_edition_pages.py` to create the `/past_editions/<year>/` page, and commit the new file in `_pages/editions/`.

The previous edition then moves to Past editions automatically.

## Publishing

Commit and push to the `website` branch. GitHub Actions rebuilds the site in a few minutes (see the repository's **Actions** tab).

Notes:
- GitHub Pages does not run custom plugins (`_plugins/`), so do not rely on them.
- The `_site/` folder is an old local build and is not used by the live site.
