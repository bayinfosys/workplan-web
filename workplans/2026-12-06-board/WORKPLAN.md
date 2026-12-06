# Workplan 2026-12-06-board: board

The site serves workplan's page and links the board of each project
that follows the protocol.

## Goal

workplan.bayis.co.uk/board/ shows any public GitHub repository's
workplans with workplan's own page, and a projects page links the
boards of workplan, wardmap and marigold.

## Context

- .github/workflows/pages.yml checks out README.md, GETTING_STARTED.md,
  PROTOCOL.md, CHANGELOG.md and LICENSE from bayinfosys/workplan master
  by sparse checkout and moves them to the site root
- bayinfosys/workplan master (0.8.0): src/workplan/web/ holds
  index.html, app.css, api.js, local.js, github.js, review.js and
  app.js; index.html loads the others by relative path; the provider
  comes from the address: host (default localhost), repo and branch;
  ?host=github.com&repo=OWNER/NAME reads a public repository from the
  browser with no token
- _config.yml: defaults give each document its layout, permalink,
  nav_order and nav_title; workplans and _workplan are excluded
- _includes/doc-nav.html lists the pages with a nav_order;
  _includes/nav.html and _data/footer.yml list the documents by hand
- _layouts/doc.html ends with a link to the page's source in
  bayinfosys/workplan, from page.path
- robots.txt allows everything and names the sitemap
- the projects: bayinfosys/workplan, the tool; bayinfosys/wardmap,
  published data about Wales, ward by ward; bayinfosys/marigold, a
  package manager and runtime for local AI applications

## Findings

- the page files carry no front matter, so Jekyll copies them as they
  are, with no Liquid (0000)
- on the site, an address without host selects the localhost provider,
  which shows its notice; the site's links always name host (0001)
- a page written in this repository would link its source in
  bayinfosys/workplan (0001)
- GitHub Pages sets no response headers, so a content security policy
  for the page is a meta tag in workplan's index.html, not this site's

## Decisions

1. The build checks out src/workplan/web/ with the documents and
   serves it unchanged at /board/.
2. robots.txt disallows /board/: what it shows belongs to the
   repositories it reads.
3. The projects are data, _data/projects.yml: name, repo and one line;
   the projects page renders a board link for each.
4. The projects page is a document page: nav_order 5, in the document
   navigation, the top navigation and the footer.
5. doc.html links page.source_url when a page sets it, else the
   document's source in bayinfosys/workplan.
6. The content security policy is raised in workplan's BACKLOG.md.

## Tasks

0000  The board in the build
0001  The projects page

## Dropped
