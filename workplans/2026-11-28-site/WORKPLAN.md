# Workplan 2026-11-28-site: site

## Goal

workplan.bayis.co.uk publishes README.md, GETTING_STARTED.md,
PROTOCOL.md and CHANGELOG.md from bayinfosys/workplan master, in the
clientlog site's style, built and deployed by GitHub Actions.

## Context

- this repository: `wp init` only; Pages source is GitHub Actions; DNS
  record workplan.bayis.co.uk set
- bayinfosys/workplan master: README.md (links GETTING_STARTED.md,
  PROTOCOL.md anchors `#wp-<command>`, LICENSE), GETTING_STARTED.md
  (links README.md, PROTOCOL.md), PROTOCOL.md, CHANGELOG.md; no front
  matter in any of them; each opens with a level 1 heading
- bayinfosys/clientlog web/frontpage: Bootstrap 5.3 from jsDelivr;
  static/marketing.css (bayis.co.uk's styles, with app components
  appended) and static/docs.css (documentation and prose); layouts
  base, page and doc; includes head, nav and footer; footer columns
  from `_data/footer.yml`; index.md opens with a dark header

## Findings

- jekyll-build-pages builds with the GitHub Pages default plugins:
  optional-front-matter renders Markdown without front matter,
  titles-from-headings takes each page title from its first heading,
  relative-links turns links to .md files into links to their pages,
  anchors kept
- titles-from-headings with `strip_title` removes that heading from the
  content, so a layout's `<h1>{{ page.title }}</h1>` is not doubled
- with the four documents at the site root, every link between them
  resolves as written; LICENSE resolves if it is checked out with them
- an Actions checkout of a public repository needs no token, so the
  build reads workplan master directly, on a schedule

## Decisions

1. The workflow checks out this repository, then README.md,
   GETTING_STARTED.md, PROTOCOL.md, CHANGELOG.md and LICENSE from
   bayinfosys/workplan master into the site root, then builds with
   jekyll-build-pages and deploys. It runs on push to master, daily,
   and by hand. No repository_dispatch.
2. This repository has no README.md of its own; workplan's README.md
   is the home page.
3. The stylesheets are clientlog's static/marketing.css and
   static/docs.css, copied unchanged to the same paths, with Bootstrap
   5.3 from jsDelivr as clientlog loads it. The layouts follow
   clientlog's: base with head, nav and footer; doc with a sidebar of
   the four documents and a link to each page's source on GitHub; home,
   clientlog's dark header above the doc layout, for README.md.
4. CNAME holds workplan.bayis.co.uk. `_config.yml` sets url, title,
   description, jekyll-sitemap, `titles_from_headings.strip_title`, and
   per document its layout, sidebar order and permalink: `/`,
   `/getting-started.html`, `/protocol.html`, `/changelog.html`.
5. A shared theme repository, bayis-application-theme, holding the
   layouts and stylesheets for clientlog, this site and later
   applications, goes to BACKLOG.md.

## Tasks

0000  Layouts and stylesheets from clientlog
0001  Configuration and the Pages workflow
0002  bayis-application-theme in the backlog

## Dropped
