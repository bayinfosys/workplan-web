# The projects page

/projects.html lists the projects that follow the protocol, each
linking its board.

Effects:

- _data/projects.yml: workplan, wardmap and marigold, each with name,
  repo and one line
- projects.md: layout doc, permalink /projects.html, nav_order 5,
  source_url to itself in bayinfosys/workplan-web; for each project its
  name, its line, a link to
  /board/?host=github.com&repo=<repo> and a link to the repository
- _layouts/doc.html: the source link is page.source_url when set
- _includes/nav.html and _data/footer.yml: Projects after Changelog

Depends: 0000
Change: feat
Audience: users
