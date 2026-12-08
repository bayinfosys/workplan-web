# REFERENCE.md on the site

The build checks out REFERENCE.md from workplan master and serves it
at /reference.html.

Effects:

- .github/workflows/pages.yml: REFERENCE.md in the sparse checkout,
  in the mv to the site root and in the header comment
- _config.yml: REFERENCE.md has layout doc, permalink /reference.html
  and nav_order 4; Changelog has nav_order 5; the comment counts five
  documents
- projects.md: nav_order 6
- _includes/nav.html and _data/footer.yml: Reference after Protocol

Depends: none
Change: feat
Audience: users
