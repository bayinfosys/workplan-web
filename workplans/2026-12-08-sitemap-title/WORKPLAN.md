# Workplan 2026-12-08-sitemap-title: sitemap and title

The sitemap leaves out the board, and a page titled as the site, in
any case, carries the site's title alone.

## Goal

sitemap.xml lists no /board/ address, and the home page's title and
og:title read "Workplan", with no " | workplan".

## Context

- sitemap.xml, built by jekyll-sitemap, lists /board/ twice; the board
  page's head says `<meta name="robots" content="noindex">`, which
  search engines report as a submitted URL marked noindex
- the board's files, copied from workplan master to board/ at each
  build, carry no front matter
- jekyll-sitemap leaves out a page or static file whose data has
  `sitemap: false`; front matter defaults in _config.yml give that data
  to files with no front matter of their own
- _includes/head.html: seo_title is the page title, with " | " and
  site.title appended when it differs from site.title; the home page's
  title, from README.md's heading, is "Workplan", and site.title is
  "workplan", so the home page reads "Workplan | workplan"

## Findings

- a case-sensitive comparison suffixes the site's title to a page
  titled as the site in another case

## Decisions

1. A front matter default sets `sitemap: false` for the path board.
2. head.html compares the two titles in lower case.

## Tasks

0000  The board out of the sitemap; the home page's title

## Dropped
