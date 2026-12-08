# Workplan 2026-12-08-reference-page: reference page

The site builds REFERENCE.md, and the home page and the navigation link
workplan's board.

## Goal

workplan.bayis.co.uk/reference.html shows REFERENCE.md from workplan
master, and every page links workplan's own board.

## Context

- bayinfosys/workplan, workplan 2026-12-08-launch: the command
  reference moves from README.md to REFERENCE.md, and README.md links
  REFERENCE.md
- .github/workflows/pages.yml: a sparse checkout of README.md,
  GETTING_STARTED.md, PROTOCOL.md, CHANGELOG.md, LICENSE and
  src/workplan/web/ from workplan master; the documents are moved to
  the site root, where jekyll-relative-links turns links to .md files
  into links to their pages; mv fails on a document master does not
  hold
- _config.yml: defaults give each document its layout, permalink and
  nav_order, 1 to 4; projects.md has nav_order 5; titles come from
  each document's first heading
- _includes/nav.html and _data/footer.yml list the pages by hand;
  _includes/doc-nav.html lists the pages with a nav_order
- _layouts/home.html: buttons for Getting started and Protocol
- the board of workplan: /board/?host=github.com&repo=bayinfosys/workplan
- workplan's README.md opens: "A git-native tool for planning,
  dispatching and reviewing work, for AI-assisted development with
  human oversight."

## Findings

- the build leaves REFERENCE.md out, so README.md's link to it has no
  page (0000)
- the board is linked from the projects page alone (0001)

## Decisions

1. REFERENCE.md is /reference.html, nav_order 4, after Protocol;
   Changelog is 5 and Projects 6.
2. Board is a button on the home page, after Protocol, and the last
   item of the navigation before GitHub.
3. The site's description is README.md's first sentence.
4. This workplan is published after workplan's 2026-12-08-launch,
   since the build moves REFERENCE.md from workplan master.

## Tasks

0000  REFERENCE.md on the site
0001  The board from every page

## Dropped
