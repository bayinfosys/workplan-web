# Configuration and the Pages workflow

The site builds from the four documents on workplan master and deploys
to workplan.bayis.co.uk.

Effects:

- CNAME: workplan.bayis.co.uk
- `_config.yml`: title, description, url, jekyll-sitemap,
  `titles_from_headings.strip_title`; defaults per document: README.md
  home, permalink `/`, nav_order 1; GETTING_STARTED.md doc,
  `/getting-started.html`, 2; PROTOCOL.md doc, `/protocol.html`, 3;
  CHANGELOG.md doc, `/changelog.html`, 4; excludes workplans and the
  checkout directory
- robots.txt: all allowed; the sitemap URL
- `.github/workflows/pages.yml`: on push to master, daily and
  workflow_dispatch; checkout; a sparse checkout of README.md,
  GETTING_STARTED.md, PROTOCOL.md, CHANGELOG.md and LICENSE from
  bayinfosys/workplan master, moved to the site root;
  configure-pages, jekyll-build-pages, upload-pages-artifact,
  deploy-pages; no repository_dispatch, no token
- the links between the documents, `#wp-<command>` anchors included,
  resolve on the built site

Depends: 0000
Change: feat
Audience: users
