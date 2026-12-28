"""dashboard 0.3.0 (before) and 0.4.0 (after): which installation's status command runs."""
import json
import os
import subprocess
import sys


def plugin(folder, value):
    folder.mkdir(parents=True)
    (folder / "dashboard.json").write_text(json.dumps({"entries": [{"label": "alpha", "icon": "🧪", "status": [
        sys.executable, "-c", "import json; print(json.dumps({'value': '%s', 'source': 'global', 'project': None, "
                              "'global': '%s'}))" % (value, value)]}]}))
    return str(folder)


def shown(subject, tmp, *args):
    env = {**os.environ, "CLAUDE_CONFIG_DIR": str(tmp / "claude"), "CODEX_HOME": str(tmp / "codex")}
    env.pop("BECAUSE_I_NEEDED_PLUGIN_DIRS", None)
    out = subprocess.run([sys.executable, str(subject / "scripts/dashboard.py"), *args, "--cwd", str(tmp / "repo"),
                          "--json"], env=env, capture_output=True, text=True)
    return [e["value"] for e in json.loads(out.stdout)["entries"]]


def claude(*order):
    def case(subject, tmp):
        (tmp / "repo").mkdir()
        cache = tmp / "claude/plugins/cache"
        installs = {"away": {"scope": "project", "projectPath": str(tmp / "elsewhere")}, "user": {"scope": "user"},
                    "outer": {"scope": "project", "projectPath": str(tmp)},
                    "inner": {"scope": "local", "projectPath": str(tmp / "repo")}}
        entries = [{**installs[name], "installPath": plugin(cache / name, name)} for name in order]
        (tmp / "claude/plugins/installed_plugins.json").write_text(json.dumps(
            {"version": 2, "plugins": {"alpha@because-i-needed": entries}}))
        return shown(subject, tmp, "--host", "claude", "--enabled", "alpha@because-i-needed")
    return case


def codex(comment, quote='"'):
    def case(subject, tmp):
        (tmp / "repo").mkdir()
        plugin(tmp / "codex/plugins/cache/because-i-needed/alpha/1.0.0", "on")
        (tmp / "codex/config.toml").write_text(f'[plugins.{quote}alpha@because-i-needed{quote}]{comment}\nenabled = true\n')
        return shown(subject, tmp, "--host", "codex")
    return case


CASES = [
    ("D12", "Claude: another project's install listed before the user's", claude("away", "user"), ["away"], ["user"]),
    ("D13", "Claude: only another project's install", claude("away"), ["away"], []),
    ("D14", "Claude: an outer project's install listed before the inner one's", claude("outer", "inner", "user"),
     ["outer"], ["inner"]),
    ("D15", "Claude: only the user's install (control)", claude("user"), ["user"], ["user"]),
    ("D16", "Codex: the plugin table's header carries a comment", codex(" # a note"), [], ["on"]),
    ("D17", "Codex: a plain header (control)", codex(""), ["on"], ["on"]),
    ("D18", "Codex: the plugin table's name in single quotes", codex("", "'"), [], ["on"]),
]
