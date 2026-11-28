# Layouts and stylesheets from clientlog

The site's layouts, includes and stylesheets, following clientlog's
web/frontpage.

Effects:

- static/marketing.css and static/docs.css: clientlog's, unchanged
- `_includes/head.html`: clientlog's, without the feed link; Bootstrap
  5.3 from jsDelivr, then marketing.css and docs.css
- `_includes/nav.html`: brand "workplan"; Getting started, Protocol,
  Changelog, GitHub
- `_includes/footer.html` and `_data/footer.yml`: columns Documents,
  Project (GitHub, PyPI, Licence) and Bay Information Systems; the
  copyright line
- `_layouts/base.html`: head, nav, content, footer, the Bootstrap
  script; no app, analytics or schema blocks
- `_layouts/doc.html`: clientlog's doc layout; the sidebar lists pages
  with `nav_order`, in that order; below the content, a link to the
  page's source in bayinfosys/workplan on GitHub
- `_layouts/home.html`: clientlog's dark header (`logo-banner`
  "workplan", the description, buttons Getting started and Protocol),
  then the doc layout's sidebar and content

Depends: none
Change: feat
Audience: users
