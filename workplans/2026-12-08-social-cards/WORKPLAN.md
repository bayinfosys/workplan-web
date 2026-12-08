# Workplan 2026-12-08-social-cards: social cards

Each page carries a preview image: a listed project's page its board
card, every other page workplan's.

## Goal

A link to any page of the site, shared on X, LinkedIn, Slack or
Discord, shows a large image: workplan's board card, or for a listed
project's page that project's card. Each project in
_data/projects.yml has a page at /projects/NAME/ with its card, linked
from the Projects page. The home page carries structured data
describing workplan.

## Context

- .github/workflows/pages.yml: checks out the documents and the board
  from workplan master, then runs actions/jekyll-build-pages on the
  repository root; rebuilds on a push, daily at 04:23 and by hand
- _includes/head.html: description, canonical, og:site_name, og:type,
  og:title, og:description, og:url, og:locale, twitter:card summary;
  no og:image
- _config.yml: title, description, url; no og_image
- _data/projects.yml: name, repo and line for workplan, wardmap and
  marigold
- projects.md: a heading, the line and Board and Repository links per
  project
- workplan 0.8.2: `wp merge`, with `card = true` in the repository's
  config, commits workplans/board.svg, a 1200x630 SVG
- raw.githubusercontent.com serves a repository's files at
  OWNER/NAME/HEAD/PATH, HEAD being the default branch; a missing file
  answers 404
- GitHub Pages' Jekyll build runs no generator plugins, so pages per
  project are written before it

## Findings

- X, Facebook and LinkedIn take PNG, JPEG, WebP or GIF as og:image, not
  SVG
- rsvg-convert, in Ubuntu's librsvg2-bin, renders the card; the card's
  font stacks end in DejaVu, which the runner has

## Decisions

1. _build/cards.py runs before the Jekyll build: for each project it
   fetches workplans/board.svg from HEAD, writes cards/OWNER-NAME.png
   with rsvg-convert, and writes projects/NAME.md. A 404 gives a page
   with no card and a line in the log; any other failure stops the
   build. Jekyll leaves _build out, as it does any folder starting
   with an underscore.
2. cards/ and projects/ are build output: .gitignore names them.
3. site.og_image is workplan's card, /cards/bayinfosys-workplan.png; a
   page's og_image replaces it. head.html writes og:image as an
   absolute URL, with its size and alt, and twitter:card
   summary_large_image.
4. The home page carries SoftwareSourceCode structured data: name,
   description, url, repository, language and licence.
5. The Projects page shows each card that exists in cards/, linked to
   the project's page.

## Tasks

0000  Cards and project pages at build time
0001  og:image and structured data
0002  The Projects page shows the cards

## Dropped
