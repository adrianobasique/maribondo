"""Build or check the self-contained Maribondo plugin using Python 3.11+."""
import argparse
import json
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/maribondo"
SKILLS = ROOT / ".agents/skills"
AGENTS = ROOT / ".codex/agents"


def package():
    agent = tomllib.loads((AGENTS / "maribondo.toml").read_text("utf-8"))
    instructions = agent["developer_instructions"]
    names = sorted(p.parent.name for p in SKILLS.glob("*/SKILL.md"))
    routed = re.findall(r"\$([\w-]+) at \.agents/skills/\1/SKILL.md", instructions)
    if sorted(routed) != names or "maribondo" in names:
        raise ValueError("Check the original agent's skill routing before packaging")
    instructions = instructions.replace(".agents/skills/", "../")
    for name in names:
        instructions = instructions.replace(f"${name} at", f"$maribondo:{name} at")
    yield "skills/maribondo/SKILL.md", f"""---
name: maribondo
description: Coordinate Maribondo requests and .NET backend delivery. Use for planning through authorized GitHub publication, including multi-step work and approval checkpoints.
---

# Maribondo

Resolve the paths below from this installed SKILL.md, never from the user's project.
Apply these rules before any specialist work. If a specialist loaded this file,
continue its requested step without recursively loading either skill again.

{instructions.strip()}
""".encode()
    yield "skills/maribondo/agents/openai.yaml", """interface:
  display_name: "Maribondo"
  short_description: "Coordene a entrega de backend .NET com aprovação humana."
  icon_large: "./assets/avatar.png"
  brand_color: "#0D2B40"
""".encode()
    yield "skills/maribondo/assets/avatar.png", (AGENTS / "maribondo/avatar.png").read_bytes()
    yield "assets/avatar.png", (AGENTS / "maribondo/avatar.png").read_bytes()
    yield "LICENSE", (ROOT / "LICENSE").read_bytes()
    rights = (ROOT / "docs/assets/IDENTIDADE-VISUAL.md").read_text("utf-8")
    yield "IDENTIDADE-VISUAL.md", rights.split("## Imagens do projeto")[0].replace(
        "../../LICENSE", "LICENSE").rstrip().encode() + b"\n"
    for name in names:
        for path in sorted((SKILLS / name).rglob("*")):
            if path.is_symlink():
                raise ValueError(f"Unexpected symlink: {path}")
            if not path.is_file() or any(part.startswith(".") for part in path.relative_to(SKILLS).parts):
                continue
            data = path.read_bytes()
            if path == SKILLS / name / "SKILL.md":
                header, body = data.decode().split("\n---\n", 1)
                body = re.sub(r"\$([\w-]+)", lambda m: "$maribondo:" + m[1]
                              if m[1] in names else m[0], body)
                data = (header + "\n---\n\n"
                        "Before acting, read [Maribondo](../maribondo/SKILL.md) unless already "
                        "loaded for this request. Follow its scope, explicit approval, backlog "
                        "and permission rules even when invoked directly.\n\n" + body.lstrip()).encode()
            yield "skills/" + path.relative_to(SKILLS).as_posix(), data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    files = dict(package())
    manifest = json.loads((PLUGIN / "plugin.json").read_text("utf-8"))
    catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text("utf-8"))
    entries = [p for p in catalog["plugins"] if p["name"] == manifest["name"]]
    if len(entries) != 1 or entries[0]["source"] != {"source": "local", "path": "./plugins/maribondo"}:
        raise SystemExit("Missing or ambiguous marketplace entry")
    errors = []
    for name, data in files.items():
        dest = PLUGIN / name
        if dest.is_file() and dest.read_bytes() == data:
            continue
        if args.check:
            errors.append(name)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
    for path in PLUGIN.rglob("*"):
        if path.is_file() and path.relative_to(PLUGIN).as_posix() not in files.keys() | {"plugin.json"}:
            errors.append(str(path))
    if errors:
        raise SystemExit("Missing, stale or unexpected files: " + ", ".join(errors))
    print(f"Maribondo {manifest['version']}: {len(files)} generated files verified")


if __name__ == "__main__":
    main()
