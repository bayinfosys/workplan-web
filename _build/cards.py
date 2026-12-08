"""Before the Jekyll build: each project in _data/projects.yml gets its
board card as cards/OWNER-NAME.png and its page as projects/NAME.md.

The card is workplans/board.svg on the repository's default branch,
which `wp merge` commits when the repository's config sets card = true.
A repository without one gets its page and no card; any other failure
to fetch or convert stops the build.

Run from the site root, with rsvg-convert and PyYAML installed:
    python3 _build/cards.py
"""

import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

import yaml

RAW = "https://raw.githubusercontent.com/{repo}/HEAD/workplans/board.svg"
CARDS = Path("cards")
PAGES = Path("projects")


def fetch(repo: str) -> bytes | None:
    """The repository's card, or None when it has none."""
    try:
        with urllib.request.urlopen(RAW.format(repo=repo), timeout=30) as response:
            return response.read()
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def convert(svg: bytes, png: Path) -> None:
    subprocess.run(["rsvg-convert", "--width", "1200", "--height", "630",
                    "--output", str(png)], input=svg, check=True)


def page(project: dict, card: str | None) -> str:
    """The project's page: front matter, its line, its card linked to its
    board, and its links."""
    repo, name = project["repo"], project["name"]
    board = f"/board/?host=github.com&repo={repo}"
    front = {
        "layout": "doc",
        "title": name,
        "permalink": f"/projects/{name}/",
        "description": project["line"],
        "source_url": "https://github.com/bayinfosys/workplan-web/blob/master/_data/projects.yml",
    }
    if card:
        front["og_image"] = card
        front["og_image_alt"] = (f"The workplan board of {repo}: its backlog, "
                                 "the workplans in progress and those merged")
    body = [project["line"], ""]
    if card:
        body += [f"[![{front['og_image_alt']}]({{{{ '{card}' | relative_url }}}})]"
                 f"({{{{ '{board}' | relative_url }}}})", ""]
    body += [f"[Board]({{{{ '{board}' | relative_url }}}}) |",
             f"[Repository](https://github.com/{repo})"]
    return ("---\n" + yaml.safe_dump(front, sort_keys=False, allow_unicode=False, width=1000)
            + "---\n\n" + "\n".join(body) + "\n")


def main() -> None:
    projects = yaml.safe_load(Path("_data/projects.yml").read_text())
    CARDS.mkdir(exist_ok=True)
    PAGES.mkdir(exist_ok=True)
    for project in projects:
        repo = project["repo"]
        svg = fetch(repo)
        card = None
        if svg is None:
            print(f"{repo}: no workplans/board.svg; its page has no card", file=sys.stderr)
        else:
            png = CARDS / (repo.replace("/", "-") + ".png")
            convert(svg, png)
            card = "/" + png.as_posix()
            print(f"{repo}: {png}")
        (PAGES / f"{project['name']}.md").write_text(page(project, card))


if __name__ == "__main__":
    main()
