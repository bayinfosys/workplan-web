# og:image and structured data

Every page names a preview image, its own or workplan's card; the home
page carries structured data.

Effects:

- _config.yml: og_image /cards/bayinfosys-workplan.png and og_image_alt
- _includes/head.html: og:image, absolute, with og:image:width,
  og:image:height and og:image:alt; twitter:card summary_large_image
  and twitter:image; on the home page, SoftwareSourceCode JSON-LD

Depends: 0000
Change: feat
Audience: users
