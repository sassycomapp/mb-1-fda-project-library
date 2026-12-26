"""Run once by David: fewer permission cards in Claude Code. Adds only; removes nothing."""
import json
import pathlib

path = pathlib.Path.home() / ".claude" / "settings.json"
data = json.loads(path.read_text())


def add(items, new):
    items.extend(x for x in new if x not in items)


add(data["sandbox"]["network"]["allowedDomains"],
    ["mybizz.live", "*.mybizz.live", "pypi.org"])
add(data["permissions"]["allow"],
    ["mcp__claude-in-chrome__*", "mcp__gbrain__query", "mcp__gbrain__search",
     "mcp__gbrain__get_page", "mcp__gbrain__list_pages"])

path.write_text(json.dumps(data, indent=2) + "\n")
print("Done:", path)
