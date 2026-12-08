# Images at the column's width

An image in a document scales to the width of the text column and
keeps its proportions.

Effects:

- static/docs.css: .doc-content img and .prose img are blocks with
  max-width 100%, height auto, box-sizing border-box, a 1px border in
  --doc-rule, a 4px radius and a 1.25rem bottom margin

Depends: none
Change: fix
Audience: users
