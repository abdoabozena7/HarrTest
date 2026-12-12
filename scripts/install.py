#!/usr/bin/env python3
"""Install HarrTest without replacing existing agent instructions or hooks.

No dependencies are downloaded, no sandbox permissions are changed, and no
repository is committed/pushed. Review this script before enabling a hook.
"""
from __future__ import annotations
import argparse
import datetime as dt
import json
import strict_io
from pathlib import Path
import shlex
import shutil
import sys

SOURCE = Path(__file__).resolve().parents[1]
START = "<!-- harrtest:begin -->"
END = "<!-- harrtest:end -->"
PACKAGE_IGNORES = shutil.ignore_patterns(
    ".git", "__pycache__", "*.pyc", ".pytest_cache", "skill.zip", ".venv", "venv",
    ".runtime-proof", ".agent_evidence", "runs", "output", ".harrtest", ".harrtest-state",
    ".env", ".env.*", "*.mp4", "*.webm", "*.trace.zip", "*.backup-*",
)


def package_ignores(directory, names):
    """Keep independent benchmark inputs outside installed production skills."""
    ignored = set(PACKAGE_IGNORES(directory, names))
    location = Path(directory).resolve()
    if location == (SOURCE / "scripts").resolve():
        ignored.add("corporate_benchmark.py")
    if location == (SOURCE / "assets").resolve():
        ignored.add("corporate")
    if location == (SOURCE / "tests").resolve():
        ignored.add("test_corporate_benchmark.py")
    return ignored


def ps_quote(text):
    return "'" + str(text).replace("'", "''") + "'"


def backup(path):
    if path.exists():
        dest = path.with_name(path.name + ".backup-" + dt.datetime.now().strftime("%Y%m%d%H%M%S%f"))
        shutil.copy2(path, dest)
        return str(dest)
    return None


def instruction_block(skill_path):
    return f'''{START}
## Evidence before accepting a software change
For implementation, debugging, refactoring or coding-agent workflow tasks,
load the `harrtest` skill at `{skill_path.as_posix()}/SKILL.md` before changing code.
Before editing or delegating, complete the skill's mandatory internal preflight:
read the real entrypoint, nearest analogous implementation, tests and local
repository conventions; decide placement, reuse, task-specific roles and checks.
No extra user-facing plan or state file is required. Verify the diff against
those source precedents, not just passing tests.
Evaluate the `execution-threshold-v1` contract before execution ceremony (`scripts/execution_gate.py` /
`team.py threshold`): keep ordinary work (`read-only` queries, data fetching,
scripts, single-page UI, small localized 1-3 file fixes) in `direct` mode—execute
and verify directly in the current agent with zero subagents, zero unrequested
git branches/worktrees, and no `.runtime-proof/` ceremony.
When explicit user intent or task risk crosses the threshold (`managed-single`,
`team-parallel`, or `corporate`), read the existing architecture, contracts,
callers, dependencies and tests, retain the exact request and a source-qualified
baseline before editing, and preserve existing behavior and user changes.
Use `team.py quickstart` (`1` owner + `1` independent QA worker) for cohesive
managed changes; split across multiple native implementation owners only when
deliverables have disjoint write scopes, a stable interface, and independent
checks. Never invent delegation, create unrequested branches/worktrees, or add
token glue edits. Require integration and independent testing on managed tiers:
IMPLEMENTED is not VERIFIED. Load visual, browser or simulation instructions
only when those criteria apply.
Assess functionality, preservation, architecture, security, performance and
resilience according to the change's actual impact and project policy. Required
checks must pass; unavailable evidence remains UNVERIFIED. NOT_APPLICABLE needs
cited impact reasoning and independent review. Do not let an aggregate score waive
a failed layer. Replay preserved behavior and retain measured before/after results.
For substantive or enrolled existing-code work, follow `references/corporate-workflow.md`:
schema-4 `corporate-v1` roots bind baseline, context, decisions and quality evidence;
schema-2 Team plans support narrow changes, dependencies and validation-only
integration. Preserve the original meaning of active schema-2/3 roots and schema-1
teams. Legacy Gold work continues under `references/v4-gold.md`.
Run `scripts/team.py --project . verify --team <id>` (and `scripts/root_gate.py verify --goal <goal-dir>`
when Corporate-enrolled) before claiming verified completion on managed tiers.
Do not alter the harness, receipts, acceptance thresholds or scope merely to pass.
Do not deactivate the task/hook to avoid a failed gate. Preserve all user safety,
privacy, spending, simulator and research restrictions. A skill grants no tool
permission and does not override system or organization policies.
{END}
'''


def merge_block(existing, block):
    # Detect previous branding to prevent concurrent duplicate auto-invocation blocks.
    # Do not delete any unrelated project instructions automatically.
    old_markers = ("<!-- prove-it:begin -->", "<!-- prove-it:end -->",
                   "<!-- oh-my-harness:begin -->", "<!-- oh-my-harness:end -->",
                   "<!-- harrnist:begin -->", "<!-- harrnist:end -->")
    if any(marker in existing for marker in old_markers):
        raise ValueError("An older skill instruction block is present. Back it up and remove its paired markers before installing the renamed skill; retain other instructions.")
    if START in existing:
        if END not in existing: raise ValueError("Malformed existing harrtest instruction block")
        before, rest = existing.split(START, 1)
        _, after = rest.split(END, 1)
        return before.rstrip() + "\n\n" + block + after.lstrip("\r\n")
    return existing.rstrip() + ("\n\n" if existing.strip() else "") + block


def install(agent, scope, project, home, with_hook=False, instructions=False, update=False, dry_run=False):
    if (with_hook or instructions) and project is None:
        raise ValueError("--project is required for repository hooks/instructions, even with a personal skill")
    if scope == "project" and project is None: raise ValueError("Project scope needs --project")
    if with_hook and agent not in {"copilot", "claude"}:
        raise ValueError("No unverified host-specific stop hook is supplied for this agent; use proof.py verify externally")
    root = home if scope == "user" else project
    location = {"copilot": ".copilot/skills" if scope == "user" else ".github/skills",
                "codex": ".agents/skills", "claude": ".claude/skills", "generic": ".agents/skills"}[agent]
    dest = root / location / "harrtest"
    if dest.exists() and dest.resolve() != SOURCE and not update:
        raise ValueError(f"Skill already exists: {dest}. Review it; pass --update for a backed-up replacement")
    script = dest / "scripts" / "proof.py"
    # Refuse duplicate stop adapters that would run the previous skill as well.
    if with_hook and agent == "copilot" and project is not None:
        for old_hook in ("prove-it.json", "oh-my-harness.json", "harrnist.json"):
            legacy = project / ".github" / "hooks" / old_hook
            if legacy.exists():
                raise ValueError(f"Legacy stop hook still exists: {legacy}. Review, back up, and remove it before installing the new hook.")
    operations = [f"Install skill at {dest}"]
    files = {}
    if instructions:
        filename = {"copilot": ".github/copilot-instructions.md", "codex": "AGENTS.md",
                    "claude": "CLAUDE.md", "generic": "AGENTS.md"}[agent]
        path = project / filename
        existing = path.read_text(encoding="utf-8-sig") if path.exists() else ""
        files[path] = merge_block(existing, instruction_block(dest))
    if with_hook:
        argv = [sys.executable, str(script), "hook", "--host", agent]
        if agent == "copilot":
            path = project / ".github" / "hooks" / "harrtest.json"
            if path.exists() and not update: raise ValueError(f"Hook exists: {path}; use --update after review")
            # Native bash/powershell keys are documented by GitHub; no shell policy bypass.
            config = {"version": 1, "hooks": {"agentStop": [{"type": "command",
                "bash": shlex.join(argv), "powershell": "& " + " ".join(ps_quote(x) for x in argv), "timeoutSec": 120}]}}
        else:
            path = project / ".claude" / "settings.local.json"
            config = strict_io.loads(path.read_text(encoding="utf-8-sig")) if path.exists() else {}
            hook_map = config.setdefault("hooks", {})
            entries = hook_map.setdefault("Stop", [])
            if not isinstance(entries, list): raise ValueError("Existing Stop hooks are not a list")
            # Claude command hooks use the host's command shell; forward slashes work
            # with Git Bash on Windows and with POSIX shells on Linux/macOS.
            cmd = " ".join(shlex.quote(str(x).replace("\\", "/")) for x in argv)
            new_entry = {"hooks": [{"type": "command", "command": cmd, "timeout": 120}]}
            if new_entry not in entries: entries.append(new_entry)
        files[path] = json.dumps(config, indent=2) + "\n"
    for path in files: operations.append(f"Merge/write {path} (backup existing file)")
    if project:
        ignore = project / ".gitignore"
        content = ignore.read_text(encoding="utf-8-sig") if ignore.exists() else ""
        if "/.runtime-proof/" not in content.splitlines():
            files[ignore] = content.rstrip() + "\n\n# Local runtime evidence can contain private data and large recordings.\n/.runtime-proof/\n"
            operations.append(f"Append evidence exclusion to {ignore}")
    if dry_run: return {"dry_run": True, "operations": operations}
    if dest.resolve().is_relative_to(SOURCE) and dest.resolve() != SOURCE:
        raise ValueError("Install target is inside the source skill; move the checkout outside discovery directories first")
    if dest.resolve() != SOURCE:
        if dest.exists():
            archive_dir = home / ".harrtest-backups"
            archive_dir.mkdir(parents=True, exist_ok=True)
            base = archive_dir / ("harrtest-" + dt.datetime.now().strftime("%Y%m%d%H%M%S%f"))
            shutil.make_archive(str(base), "zip", root_dir=dest.parent, base_dir=dest.name)
            shutil.rmtree(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(SOURCE, dest, ignore=package_ignores)
    backups = []
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and path.read_text(encoding="utf-8-sig") == content: continue
        old = backup(path)
        if old: backups.append(old)
        path.write_text(content, encoding="utf-8")
    return {"installed": str(dest), "operations": operations, "backups": backups,
            "hook_installed": with_hook, "note": "Restart the agent and verify skill/hook discovery. Host integration is not proven by file installation alone."}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--agent", choices=["copilot", "codex", "claude", "generic"], required=True)
    p.add_argument("--scope", choices=["user", "project"], default="user")
    p.add_argument("--project", type=Path)
    p.add_argument("--hooks", action="store_true")
    p.add_argument("--instructions", action="store_true")
    p.add_argument("--update", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    try:
        project = args.project.resolve() if args.project else None
        if project and not project.is_dir(): raise ValueError("Project does not exist")
        result = install(args.agent, args.scope, project, Path.home(), args.hooks,
                         args.instructions, args.update, args.dry_run)
        print(json.dumps(result, indent=2)); return 0
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(f"Installation not completed: {exc}", file=sys.stderr); return 1


if __name__ == "__main__":
    raise SystemExit(main())
