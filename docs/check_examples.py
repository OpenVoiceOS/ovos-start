#!/usr/bin/env python3
"""Compare the tables of the documentation with the source files."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []
compared = 0


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def rows(page, first_header):
    """Cells of the table whose first header cell is `first_header`."""
    lines = read(page).splitlines()
    for i, line in enumerate(lines):
        if line.startswith("| " + first_header + " |"):
            out = []
            for row in lines[i + 2:]:
                if not row.startswith("|"):
                    break
                out.append([c.strip().replace("`", "") for c in row.strip("|").split("|")])
            return out
    raise SystemExit(f"{page}: no table '{first_header}'")


def same(label, documented, source):
    global compared
    compared += 1
    print(f"{label}: {len(source)} source, {len(documented)} documented")
    if documented != source:
        errors.append(f"{label}\n  documented: {documented}\n  source:     {source}")


def block(text, start, end="\n});"):
    i = text.index(start)
    return text[i:text.index(end, i)]


scenario = read("dist/scenario.mjs")
devices = dict(re.findall(r"^  (\w+): \{ name: '([^']*)'", block(scenario, "export const DEVICES"), re.M))
same("devices", dict(rows("docs/recommendations.md", "Device id")), devices)

languages = dict(re.findall(r"'([a-z]+-[a-z]+)': '([^']*)'", block(scenario, "export const LANGUAGES", "\n")))
examples = json.loads(block(read("dist/starter-examples.mjs"), "const examples=", "\n};").split("=", 1)[1] + "}")
table = rows("docs/localization.md", "Code")
documented = {r[0]: (r[1], int(r[2]), r[3]) for r in table if r[1] != "not supported"}
source = {code: (name, len(examples.get(code, [])),
                 next((e["phrase"] for e in examples.get(code, []) if e["kind"] == "time"), ""))
          for code, name in languages.items()}
same("languages and example sentences", documented, source)
same("unsupported languages", [r[0] for r in table if r[1] == "not supported" and r[0] in languages], [])

defaults = dict(re.findall(r"(\w+): ('[^']*'|true|false|null)",
                           block(scenario, "export const DEFAULTS", " });")))
defaults = {k: v.strip("'") for k, v in defaults.items()}
recipe = rows("docs/recommendations.md", "Field")
same("recipe defaults", {r[0]: r[1] for r in recipe}, defaults)
enums = {k: re.findall(r"'([^']*)'", v) for k, v in
         re.findall(r"(\w+): \{ type: 'string', enum: \[([^\]]*)\]", scenario)}
same("recipe values", {r[0]: r[2].split(", ") for r in recipe if r[0] in enums and r[0] != "experience"},
     enums)

handoff = block(read("dist/handoff.mjs"), "pi: 'Needs", "\n  }")
handoff = dict(re.findall(r"(\w+): '([^']*)'", handoff))
same("target requirements", dict(rows("docs/device-check.md", "Device id")), handoff)

distros = re.findall(r"label:'([^']*)',version:'([^']*)',osId:'[^']*',family:'(\w+)'",
                     block(read("dist/distributions.mjs"), "export const DISTRIBUTIONS"))
same("distributions", [tuple(r) for r in rows("docs/device-check.md", "Distribution")], distros)

prerequisites = read("dist/prerequisites.mjs")
commands = dict(re.findall(r"^  (\w+):\{label:'[^']*',command:'([^']*)'\}", prerequisites, re.M))
same("package commands", dict(rows("docs/device-check.md", "Package family")), commands)

worker = read("server/relay/server/worker.mjs")
events = []
for name in ("ranks", "phases", "completions", "checks"):
    body = re.search(r"const %s\s*=\s*Object\.freeze\(\{(.*?)\}\);" % name, worker, re.S).group(1)
    events += re.findall(r"(\w+)\s*:", body)
events += ["needs_attention", "failed", "cancelled"]
same("events", sorted(r[0] for r in rows("docs/api.md", "Event")), sorted(events))

progress = read("dist/install-progress.mjs")
statuses = re.findall(r"^  (\w+):\[", block(progress, "const messages={", "\n};"), re.M)
same("status values", [r[0] for r in rows("docs/install-progress.md", "Status")], statuses)

node_api = read("server/node-api.mjs")
env_names = sorted(set(re.findall(r"env\.([A-Z_]+)", node_api)))
config = rows("docs/self-hosting.md", "Variable")
same("environment variables", sorted(r[0] for r in config), env_names)
documented = {r[0]: r[1] for r in config}
port = re.search(r"env\.PORT === undefined \? (\d+)", node_api).group(1)
database = re.search(r"'(/var/lib/[^']*\.sqlite)'", node_api).group(1)
same("configuration defaults", (documented["PORT"], documented["DATABASE_PATH"]), (port, database))

limits = dict(rows("docs/api.md", "Limit"))
numbers = re.search(r"requests = limiter\((\d+), (\d+)\), creations = limiter\((\d+), (\d+)\)", node_api)
source = list(numbers.groups()) + [
    re.search(r"count\.n>=(\d+)", worker).group(1),
    re.search(r"get\(\)\.n >= (\d+)", node_api).group(1),
    re.search(r"row\.updates>=(\d+)", worker).group(1),
    re.search(r"connections \? (\d+) : (\d+)", node_api).group(2),
    re.search(r"connections \? (\d+) : (\d+)", node_api).group(1),
    re.search(r"RECIPE_TTL_SECONDS\s*=\s*(\d+)", read("dist/recipe-code.mjs")).group(1),
    re.search(r"TTL_SECONDS = (\d+)", worker).group(1),
]
documented = [limits[k].split()[0] for k in (
    "Requests in one minute, for each client address", "Requests in one minute, total",
    "Records created in one minute, for each client address", "Records created in one minute, total",
    "Records for each owner", "Records in the database", "Accepted events that change a record",
    "Request body", "Request body of /api/connections", "Lifetime of a setup code", "Lifetime of a record")]
same("limits", documented, source)

scripts = json.loads(read("package.json"))["scripts"]
documented = {r[0].replace("npm run ", "").replace("npm ", ""): r[1] for r in rows("docs/development.md", "Script")}
same("npm scripts", documented, scripts)

keys = sorted(set(re.findall(r"'(ovos[.\-][a-z.\-]+(?:v\d))'",
                             "".join(p.read_text(encoding="utf-8") for p in (ROOT / "dist").glob("*.*js")))))
same("browser storage keys", sorted(r[0] for r in rows("docs/development.md", "Key")), keys)

links = dict(re.findall(r"(\w+):'([^']*)'", block(read("dist/post-install-content.mjs"), "export const GUIDE_LINKS")))
cards = {"Skills": "skills", "Home Assistant": "homeassistant", "AI": "ai", "Satellite": "satellite", "Help": "community"}
same("guide links", {cards.get(r[0], r[0]): r[2] for r in rows("docs/post-install.md", "Card")}, links)

command = re.search(r"CHECK_COMMAND='([^']*)'", progress).group(1)
same("check command", re.findall(r"^```bash\n(.*?)\n```", read("docs/post-install.md"), re.M | re.S), [command])

steps = dict(re.findall(r"(\w+):'([^']*)'", block(progress, "const COMPLETED_STEPS", "\n")))
checkpoints = [(label, ", ".join(steps[i] for i in re.findall(r"'(\w+)'", ids)) or "none") for label, ids in
               re.findall(r"label:'([^']*)'.*?receiptIds:\[([^\]]*)\]",
                          block(progress, "const INSTALLATION_CHECKPOINTS", "\n]"))]
same("checkpoints", [tuple(r) for r in rows("docs/install-progress.md", "Checkpoint")], checkpoints)

titles = dict(re.findall(r"^  (\w+):\['([^']*)'", block(progress, "const messages={", "\n};"), re.M))
view = read("dist/post-install.mjs")
working = re.findall(r"'(\w+)'", re.search(r"const working=\[([^\]]*)\]", view).group(1))
for status in working:
    titles[status] = re.search(r"working\?'([^']*)'", view).group(1)
titles["voice_ready"] = re.search(r"celebrate\?'([^']*)'", view).group(1)
same("page headings", dict(rows("docs/install-progress.md", "Status")), titles)


def number(pattern, text=worker):
    return int(re.search(pattern, text).group(1))


ranks = re.findall(r"(\w+):\d", re.search(r"const ranks = Object\.freeze\(\{(.*?)\}\)", worker).group(1))
state = dict(enumerate(ranks, 1))
late = re.search(r"\(rank>=(\d+)&&row\.rank<(\d+)\)", worker)
accepted = {name: "While no later milestone is recorded" if rank < int(late.group(1))
            else f"After {state[int(late.group(2))]}" for rank, name in state.items()}


def group(name):
    return re.findall(r"(\w+):", re.search(r"const %s\s*=\s*Object\.freeze\(\{(.*?)\}\);" % name, worker, re.S).group(1))


until = state[number(r"if\(row\.rank>(\d+)\|\|phases\[event\]<phase\)") + 1]
since = state[number(r"Object\.hasOwn\(completions,event\)\)\{\s*if\(row\.rank<(\d+)\)")]
checked = state[number(r"Object\.hasOwn\(checks,event\)\)\{\s*if\(row\.rank<(\d+)\)")]
attention = state[number(r"event==='needs_attention'\)\{\s*if\(row\.rank<(\d+)\)")]
stopped = state[number(r"event==='cancelled'\)return row\.rank<(\d+)")]
accepted.update({name: f"Until {until}, and not below the recorded phase" for name in group("phases")})
accepted.update({name: f"From {since}" for name in group("completions")})
accepted.update({name: f"After {checked}" for name in group("checks")})
accepted.update({"needs_attention": f"After {attention}", "failed": f"Before {stopped}", "cancelled": f"Before {stopped}"})
same("accepted events", dict(rows("docs/api.md", "Event")), accepted)

short_codes = read("docs/short-codes.md")
length = re.search(r"digit < (\d+); digit", read("dist/recipe-code.mjs")).group(1)
capability = re.search(r"launchToken\.length!==(\d+)", read("dist/short-setup.mjs")).group(1)
same("code lengths", (re.findall(r"code of (\d+) characters", short_codes),
                      re.findall(r"capability of (\d+) characters", short_codes)), ([length], [capability]))

port = re.search(r"http\.server (\d+)", scripts["start"]).group(1)
same("preview port", re.findall(r"http://127\.0\.0\.1:(\d+)", read("README.md")), [port])

local = re.findall(r'"(\w+)": ?\{"viewBox": ?"0 0 24 24"', read("dist/icons.mjs"))
drawn = dict((r[0], r[1]) for r in rows("docs/assets.md", "Set"))["Drawings of this repository"]
same("drawn icons", sorted(drawn.removesuffix(" icons").lower().replace(" and ", ", ").split(", ")), sorted(local))

pages = [ROOT / "README.md", ROOT / "AGENTS.md", *sorted((ROOT / "docs").glob("*.md"))]
names = set()
for page in pages:
    names.update(re.findall(r"`((?:dist|server|scripts|deploy|test)/[\w./-]+\.\w+)`", page.read_text(encoding="utf-8")))
same("named files exist", sorted(n for n in names if (ROOT / n).exists()), sorted(names))

print(f"{compared} comparisons, {len(errors)} differences")
for error in errors:
    print(error)
sys.exit(1 if errors else 0)
