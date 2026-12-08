# Workplan 2026-12-08-doc-images: doc images

An image in a document scales to the width of the text column.

## Goal

The screenshots in README.md show whole on the site's home page, at the
width of the text column, at any window width.

## Context

- workplan's README.md, from 2026-12-08-launch, holds three screenshots,
  1600 px wide, linked from raw.githubusercontent.com
- static/docs.css: .doc-content and .prose hold a document's text, at
  most 46rem wide; it styles headings, lists, code and tables, and no
  images
- Bootstrap 5.3, from _includes/head.html, sets box-sizing to
  border-box on every element
- the documents carry no front matter, so the rule goes in the
  stylesheet

## Findings

- an image keeps its own width, so the 1600 px screenshots run past the
  column and off the screen (0000)

## Decisions

1. One rule in static/docs.css: an image in .doc-content or .prose is a
   block at most the column's width, with its height in proportion, a
   1px border in --doc-rule and the bottom margin of a code block.
2. box-sizing is set in the rule, so the border counts within the width
   whatever the framework sets.

## Tasks

0000  Images at the column's width

## Dropped
