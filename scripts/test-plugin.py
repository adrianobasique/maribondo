"""Smoke-test a local Git snapshot without modifying the user's Codex profile."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = "universo-basique"
PLUGIN = "maribondo@" + CATALOG


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def test(tmp):
    home, repo, clone, project = (tmp / name for name in ("home", "source", "clone", "empty project"))
    codex_home = home / ".codex"
    codex_home.mkdir(parents=True)
    project.mkdir()
    env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "PATHEXT", "LANG") if k in os.environ}
    env.update(HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(codex_home),
               XDG_CONFIG_HOME=str(home / ".config"), XDG_CACHE_HOME=str(home / ".cache"),
               GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0")

    def run(*args, cwd=project):
        return subprocess.check_output(args, cwd=cwd, env=env, text=True, timeout=60).strip()

    def plugin(*args):
        return run("codex", "plugin", *args)

    def state():
        return json.loads(plugin("list", "--marketplace", CATALOG, "--available", "--json"))

    print(run("codex", "--version"))
    run("git", "init", "-q", "-b", "main", str(repo))
    for folder in (".agents/plugins", "plugins"):
        shutil.copytree(ROOT / folder, repo / folder)
    run("git", "add", ".agents/plugins", "plugins", cwd=repo)
    run("git", "-c", "user.name=Local Test", "-c", "user.email=test@example.invalid",
        "commit", "-qm", "test: snapshot local marketplace", cwd=repo)
    run("git", "clone", "-q", "--no-local", str(repo), str(clone))
    print(plugin("marketplace", "add", str(clone)))
    require(any(p["pluginId"] == PLUGIN for p in state()["available"]), "Plugin missing")
    print(plugin("add", PLUGIN))
    entry = next(p for p in state()["installed"] if p["pluginId"] == PLUGIN)
    require(entry["installed"] and entry["enabled"], "Plugin disabled")
    installed = codex_home / "plugins/cache" / CATALOG / "maribondo" / entry["version"]
    source = clone / "plugins/maribondo"
    require(installed.is_dir(), "Missing plugin cache")
    for path in source.rglob("*"):
        if path.is_file():
            require((installed / path.relative_to(source)).read_bytes() == path.read_bytes(), path)
    rules = (installed / "skills/maribondo/SKILL.md").read_text("utf-8")
    require("Wait for explicit user approval" in rules and "verified, unblocked Task" in rules,
            "Missing approval or backlog gate")
    for skill in (ROOT / ".agents/skills").glob("*/SKILL.md"):
        target = installed / "skills" / skill.parent.name / "SKILL.md"
        require(f"../{skill.parent.name}/SKILL.md" in rules, target)
        require("../maribondo/SKILL.md" in target.read_text("utf-8"), target)
    print(plugin("remove", PLUGIN))
    require(not installed.exists() and not state()["installed"], "Plugin still installed")
    print(plugin("marketplace", "remove", CATALOG))
    require(CATALOG not in plugin("marketplace", "list"), "Marketplace still configured")
    require(not list(project.iterdir()), "Unexpected files in target project")
    print("Isolated installation, package contents, routing and removal verified.")


if __name__ == "__main__":
    subprocess.run([sys.executable, ROOT / "scripts/build-plugin.py", "--check"], check=True)
    with tempfile.TemporaryDirectory(prefix="maribondo-test-") as folder:
        test(Path(folder).resolve())
