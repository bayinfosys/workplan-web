# The board in the build

The site serves workplan's page at /board/, as it stands on workplan
master.

Effects:

- pages.yml: the sparse checkout adds src/workplan/web/; the files
  move to board/ in the site root; the header comment names them
- /board/?host=github.com&repo=bayinfosys/workplan shows workplan's
  workplans
- robots.txt: Disallow: /board/

Depends: none
Change: feat
Audience: users
