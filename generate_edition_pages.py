import os
import yaml

# Writes one page per edition listed in _data/editions.yml.
# GitHub Pages does not run custom plugins, so these pages have to be committed.
# Run this after adding a new edition: python generate_edition_pages.py

content = """---
year: {year}
layout: editions
title: NLP4CALL {year}
permalink: /past_editions/{year}/
redirect_from:
  - /current/past_editions/{year}/
---
"""

with open("./_data/editions.yml", encoding="utf-8") as F:
    editions = yaml.safe_load(F)

os.makedirs("./_pages/editions", exist_ok=True)
for ed in editions:
    year = str(ed["year"])
    with open("./_pages/editions/{}.md".format(year), mode="w", encoding="utf-8") as F:
        F.write(content.format(year=year))
