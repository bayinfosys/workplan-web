---
layout: doc
title: Projects
permalink: /projects.html
nav_order: 5
description: >-
  Projects planned with workplan, each with its board: the workplans,
  tasks and backlog, read from the repository.
source_url: https://github.com/bayinfosys/workplan-web/blob/master/projects.md
---

These projects plan their work with workplan. Each board reads the
repository's workplans, tasks, diffs and backlog from GitHub in the
browser, as they stand on its parent branch.

{% for p in site.data.projects %}
## {{ p.name }}

{{ p.line }}

[Board]({{ '/board/' | relative_url }}?host=github.com&repo={{ p.repo }}) |
[Repository](https://github.com/{{ p.repo }})
{% endfor %}
