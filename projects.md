---
layout: doc
title: Projects
permalink: /projects.html
nav_order: 6
description: >-
  Projects planned with workplan, each with its board: the workplans,
  tasks and backlog, read from the repository.
source_url: https://github.com/bayinfosys/workplan-web/blob/master/projects.md
---

These projects plan their work with workplan. Each board reads the
repository's workplans, tasks, diffs and backlog from GitHub in the
browser, as they stand on its parent branch.

{% for p in site.data.projects %}
{%- assign page_url = '/projects/' | append: p.name | append: '/' | relative_url -%}
{%- assign slug = p.repo | replace: '/', '-' -%}
{%- assign card = '/cards/' | append: slug | append: '.png' -%}
{%- assign built = site.static_files | where: "path", card %}
## [{{ p.name }}]({{ page_url }})

{{ p.line }}
{% if built.size > 0 %}
[![The workplan board of {{ p.repo }}]({{ card | relative_url }})]({{ page_url }})
{% endif %}
[Board]({{ '/board/' | relative_url }}?host=github.com&repo={{ p.repo }}) |
[Repository](https://github.com/{{ p.repo }})
{% endfor %}
