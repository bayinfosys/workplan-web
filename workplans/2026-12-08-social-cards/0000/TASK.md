# Cards and project pages at build time

Each build writes each listed project's card as cards/OWNER-NAME.png
and its page as projects/NAME.md.

Effects:

- _build/cards.py: reads _data/projects.yml; per project, fetches
  workplans/board.svg from raw.githubusercontent.com at HEAD, writes
  the PNG with rsvg-convert, and writes the page: layout doc, title,
  permalink /projects/NAME/, description from the line, og_image and
  og_image_alt when the card exists, the card linked to the board, and
  Board and Repository links; a 404 prints a line and writes the page
  without the card
- .github/workflows/pages.yml: a step after the board's, installing
  librsvg2-bin and PyYAML and running _build/cards.py
- .gitignore: cards/ and projects/

Depends: none
Change: feat
Audience: users
