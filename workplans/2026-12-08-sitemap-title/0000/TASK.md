# The board out of the sitemap; the home page's title

sitemap.xml leaves out the board, and a page titled as the site in any
case has no " | workplan".

Effects:

- _config.yml: a default with scope path board and value
  `sitemap: false`
- _includes/head.html: seo_title gains " | " and site.title only when
  the two differ in lower case

Depends: none
Change: fix
Audience: users
