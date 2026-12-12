# zae stack, milestone 1: pin, tooling, tracker hook. Implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `zae` carries Matt Pocock's, tstack's and superpowers' skills pinned and unchanged, can turn a pinned skill into a tracked fork and merge upstream into it, is linted and tested in CI, and has a SessionStart hook that gives Matt's skills their issue tracker, labels, domain docs and conventions with no setup.

**Architecture:** `scripts/zae-vendor.py` gains a second record file, `plugins/zae/forked.json`, and three commands (`fork`, fork-aware `status`, `merge`). A new `scripts/lint-skills.py` runs from `validate-plugins.sh`. The hook is `plugins/zae/hooks/session_start.py`, printing paths into `plugins/zae/references/`. Tests are pytest, run with uv, against throwaway local git repos as upstreams.

**Tech Stack:** Python 3.11+ standard library for every script; pytest via uv (`pyproject.toml` dev group) for tests; git; GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-12-11-own-skill-stack-design.md`

## Global Constraints

- Every script uses the Python standard library only; pytest is a test dependency, never a runtime one.
- Tests run with `uv run pytest`, locally and in CI.
- A script finds the repo it works on from the current directory (`git rev-parse --show-toplevel`), never by counting folders up from itself (`parents[`) to reach a repo. The plugin's own files come from `${CLAUDE_PLUGIN_ROOT}` (hooks) or the script's own folder.
- No `.claude/plugins/` path in any skill file.
- The hook never fails a session: any error reads as "not checked", and it exits 0.
- Commit titles: `type(area): Plain sentence`, no gitmoji, seven types (`feat fix docs test refactor perf chore`).
- Pinned components are byte-identical to upstream; `zae-vendor.py check` proves it.
- `plugin.json` has no `agents` field; `./scripts/validate-plugins.sh` must pass.

## Review Focus

1. `update` run on a forked skill must refuse, never overwrite our edits with upstream's (Task 2).
2. `status` when a fork's upstream path no longer exists reports it as gone and exits 2, without a traceback (Task 3).
3. `merge` when upstream deleted a file we edited keeps our file and reports a conflict (Task 4).
4. `merge` leaves conflict markers in a file: the lint fails, so they cannot be committed unnoticed (Tasks 1 and 4).
5. The hook in a directory that is not a git repo, or with a malformed `.claude/settings.json`, still prints its lines and exits 0 (Task 5).

---

### Task 1: Test setup and the skill lint

**Files:**
- Create: `pyproject.toml`
- Create: `tests/conftest.py`
- Create: `scripts/lint-skills.py`
- Create: `tests/test_lint_skills.py`
- Modify: `scripts/validate-plugins.sh` (run the lint after the per-plugin loop; its exit status joins `ERRORS`)
- Modify: `.github/workflows/validate-plugins.yml`

**Interfaces:**
- Produces: `tests/conftest.py` fixtures used by Tasks 2–5:
  - `upstream(tmp_path) -> Upstream`: a local git repo with an MIT `LICENSE` at its root and `uploadpack.allowFilter=true`. `Upstream.url -> str` (`file://...`), `Upstream.write(files: dict[str, str | None]) -> str` writes (or deletes, for `None`) files, commits, and returns the commit sha.
  - `vendor(tmp_path) -> module`: imports `scripts/zae-vendor.py` (via `importlib.util.spec_from_file_location`, name `zae_vendor`) and points its `PLUGIN`, `LOCK`, `LICENSES` and (after Task 2) `FORKS` at `tmp_path / "plugins/zae"`, which holds `vendored.json` = `{"components": {}}`.
- Produces: `lint(plugins_dir: Path) -> tuple[list[str], list[str]]` (errors, warnings) in `scripts/lint-skills.py`; CLI `scripts/lint-skills.py [plugins_dir]` prints each as `ERROR <file>: <why>` / `WARN <file>: <why>` and exits 1 on any error.

The lint's rules:
- error: `.claude/plugins/` in any file under `plugins/*/skills/`;
- error: `parents[` in any `*.py` under `plugins/`;
- error: a line that is exactly `=======`, or starts with `<<<<<<< ` or `>>>>>>> `, in any file under `plugins/`;
- error, for `plugins/zae` skills that are **not** in its `vendored.json` (forks and our own): a backticked `/<name>` or `/zae:<name>`, or "the `<name>` skill", where `<name>` is no skill folder in `plugins/zae/skills/` and not one of Claude Code's built-in commands `compact`, `clear`, `help`, `init`, `config`, `model`, `context`, `review`, `loop`, `schedule`;
- warning: a `SKILL.md` longer than 200 lines.

- [ ] **Step 1:** Write `pyproject.toml`: `[project] name = "claude-plugins-tools"`, `version = "0"`, `requires-python = ">=3.11"`, no dependencies; `[dependency-groups] dev = ["pytest>=8"]`; `[tool.pytest.ini_options] testpaths = ["tests"]`. Run `uv run pytest --version`; expected: a pytest version line.
- [ ] **Step 2:** Write `tests/conftest.py` with the two fixtures above.
- [ ] **Step 3: Write the failing tests** in `tests/test_lint_skills.py`, each building a small `plugins/` tree under `tmp_path`:
  - `test_plugin_path_in_skill_is_an_error`: a SKILL.md containing `.claude/plugins/foresight/scripts/x.py` → one error naming that file.
  - `test_parents_index_in_script_is_an_error`: `plugins/zae/scripts/x.py` with `ROOT = Path(__file__).parents[4]` → one error.
  - `test_conflict_markers_are_an_error`: a SKILL.md with `<<<<<<< ours` / `=======` / `>>>>>>> theirs` lines → error.
  - `test_unknown_skill_reference_in_fork_is_an_error`: `plugins/zae/skills/a/SKILL.md` (not in vendored.json) mentions `` `/zae:nope` `` → error; mentioning `` `/a` `` or `` `/compact` `` → none.
  - `test_unknown_reference_in_pinned_skill_is_ignored`: the same text in a skill listed in `vendored.json` → no error.
  - `test_long_skill_is_a_warning`: a 201-line SKILL.md → zero errors, one warning.
- [ ] **Step 4:** Run `uv run pytest tests/test_lint_skills.py -v`; expected: FAIL (`lint-skills.py` missing).
- [ ] **Step 5:** Implement `scripts/lint-skills.py`.
- [ ] **Step 6:** Run `uv run pytest tests/test_lint_skills.py -v`; expected: 6 passed. Run `python3 scripts/lint-skills.py plugins/`; expected: exit 0 on the current repo (warnings allowed).
- [ ] **Step 7:** Wire it in: `validate-plugins.sh` runs `python3 scripts/lint-skills.py "$PLUGINS_DIR"` once after the loop. In the workflow, add `scripts/**`, `tests/**` and `pyproject.toml` to both `paths` filters, add steps `astral-sh/setup-uv@v6`, then `uv run pytest -v` and `python3 scripts/zae-vendor.py check`. Run `./scripts/validate-plugins.sh`; expected: "All plugins validated successfully".
- [ ] **Step 8: Commit** `feat(ci): Plugins are linted for install paths, conflict markers and missing skills, and tested with pytest`.

### Task 2: `fork` turns a pinned skill into a tracked fork

**Files:**
- Modify: `scripts/zae-vendor.py` (docstring usage, `FORKS` constant, `load_forks`, `save_forks`, `fork`, `update`, `check`, `main`)
- Test: `tests/test_zae_vendor_fork.py`

**Interfaces:**
- Consumes: fixtures `upstream`, `vendor` (Task 1).
- Produces:
  - `FORKS = PLUGIN / "forked.json"`; `load_forks() -> dict` (returns `{"components": {}}` when the file is absent); `save_forks(forks: dict) -> None` (sorted, indented 2, trailing newline, like `save_lock`).
  - A fork record: `{"upstream", "path", "ref", "license", "license_file", "forked_on"}` (`forked_on` is today's ISO date).
  - `fork(dest: str) -> int`, CLI `zae-vendor.py fork <dest>`.

- [ ] **Step 1: Write the failing tests:**
  - `test_fork_moves_the_record`: `add` a skill from `upstream`, then `fork("skills/s")` → returns 0; `vendored.json` lacks `skills/s`; `forked.json["components"]["skills/s"]` has the same `upstream`, `path`, `ref`, `license_file`, and a `forked_on`; the skill's files are unchanged.
  - `test_fork_refuses_unknown_and_twice`: `fork("skills/none")` raises `SystemExit`; forking `skills/s` a second time raises `SystemExit`.
  - `test_update_refuses_a_fork`: after `fork`, edit the skill's SKILL.md, then `update("skills/s", None, False)` raises `SystemExit` with a message containing `merge`; the edit is still there.
  - `test_check_counts_forks_apart`: after `fork` and an edit, `check()` returns 0 and prints `1 forked`.
  - `test_check_fails_on_fork_missing_license`: delete the fork's license file → `check()` returns 1.
- [ ] **Step 2:** Run `uv run pytest tests/test_zae_vendor_fork.py -v`; expected: FAIL (`fork` not defined).
- [ ] **Step 3:** Implement. `update` dies with `<dest> is a fork; bring upstream in with \`merge <dest>\`` when `dest` is in `forked.json`. `check` skips hashing forks, checks each fork's folder and license file exist, and its summary reads `ok: <n> vendored components match vendored.json; <n> forked; <n> of our own`.
- [ ] **Step 4:** Run the tests; expected: 5 passed. Run `uv run pytest -v`; expected: all pass.
- [ ] **Step 5: Commit** `feat(zae): zae-vendor.py fork turns a pinned skill into a fork it tracks`.

### Task 3: `status` lists upstream commits for each fork

**Files:**
- Modify: `scripts/zae-vendor.py` (`fetch_history`, `upstream_commits`, `status`)
- Test: `tests/test_zae_vendor_status.py`

**Interfaces:**
- Consumes: `load_forks()` (Task 2).
- Produces: `fetch_history(url: str, dest: Path) -> str` (a full fetch of `HEAD`, returning its sha); `upstream_commits(clone: Path, since: str, path: str) -> list[str]` (one `"<short sha> <YYYY-MM-DD> <subject>"` per commit in `since..FETCH_HEAD` touching `path`, newest first). Task 4 uses both.

- [ ] **Step 1: Write the failing tests:**
  - `test_status_lists_commits_touching_the_fork`: fork `skills/s`; upstream then commits once to `skills/s/SKILL.md` ("touch s") and once to `other.md` ("touch other") → `status()` returns 2, prints `skills/s` with `touch s` and not `touch other`.
  - `test_status_quiet_fork_is_current`: no upstream commits since the fork → `status()` returns 0, prints `skills/s` as up to date.
  - `test_status_fork_path_gone`: upstream deletes `skills/s` → `status()` returns 2 and prints `gone`; no traceback.
- [ ] **Step 2:** Run `uv run pytest tests/test_zae_vendor_status.py -v`; expected: FAIL.
- [ ] **Step 3:** Implement; keep the existing pinned-component lines unchanged and add one block per fork after them. A GitHub upstream also prints its compare link, as `vendor` does.
- [ ] **Step 4:** Run the tests; expected: 3 passed; `uv run pytest -v` all pass.
- [ ] **Step 5: Commit** `feat(zae): zae-vendor.py status lists the upstream commits each fork has not taken`.

### Task 4: `merge` brings upstream into a fork

**Files:**
- Modify: `scripts/zae-vendor.py` (`merge_file`, `merge`, `main`)
- Test: `tests/test_zae_vendor_merge.py`

**Interfaces:**
- Consumes: `fetch_history`, `upstream_commits` (Task 3); `load_forks`, `save_forks` (Task 2).
- Produces: `merge_file(ours: Path, base: str | None, theirs: str | None) -> str` returning one of `"merged"`, `"conflict"`, `"added"`, `"deleted"`, `"kept"` (`None` means the file is absent at that side); `merge(dest: str) -> int`, CLI `zae-vendor.py merge <dest>`, returning 1 when any file conflicts, else 0.

`merge_file`'s cases: both sides present → `git merge-file -p` into `ours`, `"conflict"` when it reports conflicts; upstream added a file we lack → write it, `"added"`; upstream deleted a file we left as it was → delete it, `"deleted"`; upstream deleted a file we changed → leave ours, `"conflict"`; we deleted a file upstream changed → leave it absent, `"kept"`.

- [ ] **Step 1: Write the failing tests** (each forks `skills/s`, edits it, then commits upstream):
  - `test_merge_clean`: we change line 1, upstream changes line 5 → `merge` returns 0; the file has both changes; `forked.json` `ref` equals upstream's new sha; `merged_on` is set.
  - `test_merge_conflict_writes_markers`: both change line 1 → returns 1; the file contains `<<<<<<<`; `ref` still moves to the new sha; `lint(plugins_dir)` reports an error for the file.
  - `test_merge_upstream_adds_file`: upstream adds `skills/s/extra.md` → it appears, returns 0.
  - `test_merge_upstream_deletes_edited_file`: upstream deletes `skills/s/SKILL.md`, which we edited → our file is kept, returns 1, output names the file.
  - `test_merge_nothing_new`: no upstream commits → returns 0, prints that nothing changed, files untouched.
- [ ] **Step 2:** Run `uv run pytest tests/test_zae_vendor_merge.py -v`; expected: FAIL.
- [ ] **Step 3:** Implement. `merge` prints the commits it took (from `upstream_commits`) and one line per file with its outcome, then `Read the diff before committing.` It never commits.
- [ ] **Step 4:** Run the tests; expected: 5 passed; `uv run pytest -v` all pass.
- [ ] **Step 5:** Update `plugins/zae/README.md`'s "Managing picks" with `fork`, `merge` and what `status` shows for forks.
- [ ] **Step 6: Commit** `feat(zae): zae-vendor.py merge brings upstream changes into a fork, three ways`.

### Task 5: The hook provides the tracker, labels, domain docs and conventions

**Files:**
- Create: `plugins/zae/references/issue-tracker.md`: Matt's `setup-matt-pocock-skills/issue-tracker-github.md` at `26fa27ad68141638ee4bc87a99b37dbca79a13da`, with "PRs as a request surface" set to **no** and its "never file into `mattpocock/skills`" line kept; credited to Matt (MIT) in a first-line comment.
- Create: `plugins/zae/references/triage-labels.md`: Matt's `triage-labels.md` table with "Label in our tracker" set to `triage:needs-triage`, `triage:needs-info`, `triage:ready-for-agent`, `triage:ready-for-human`, `triage:wontfix`, plus a row for `triage:parked` ("An idea parked on purpose: open, in no milestone").
- Create: `plugins/zae/references/domain.md`: Matt's `domain.md` template filled in as single-context: `GLOSSARY.md` at the repo root, ADRs in `docs/adr/`.
- Create: `plugins/zae/references/conventions.md`: the spec's Conventions section (titles, squash merging, PR body sections, label families `triage:`, `wayfinder:`, `origin:`, `area:`, issue types Epic/Feature/Task/Bug/Chore, milestones `E<n> Title`), written to the plain-language rule. The changelog line says release notes come from git history; it names no script yet.
- Create: `plugins/zae/hooks/hooks.json` (SessionStart, matcher `startup|clear|compact`, command `python3 "${CLAUDE_PLUGIN_ROOT}/hooks/session_start.py"`, timeout 10)
- Create: `plugins/zae/hooks/session_start.py`
- Test: `tests/test_session_start.py`

**Interfaces:**
- Produces: `context(repo: Path | None, plugin_root: Path) -> str` (the text; empty in a repo that enables foresight) and `main() -> int` (always 0; prints `{"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": <text>}}`, or nothing when the text is empty). `repo` comes from `git rev-parse --show-toplevel` in the current directory (`None` outside a repo); `plugin_root` from the `CLAUDE_PLUGIN_ROOT` environment variable, falling back to the script's parent's parent.

The text, in the shape `setup-matt-pocock-skills` writes into a CLAUDE.md:

```markdown
## Agent skills (zae)

### Issue tracker

GitHub issues, through `gh`. See `<path>`.

### Triage labels

`triage:` labels. See `<path>`.

### Domain docs

Single context: `GLOSSARY.md` at the repo root, ADRs in `docs/adr/`. See `<path>`.

### Conventions

Commit and pull request titles, merging, labels and issue types. See `<path>`.
```

Each `<path>` is absolute: `<repo>/docs/agents/<file>` when the repo has that file (`issue-tracker.md`, `triage-labels.md`, `domain.md`), otherwise `<plugin_root>/references/<file>`. Conventions always point to the plugin.

- [ ] **Step 1: Write the failing tests:**
  - `test_points_to_plugin_references`: an empty git repo → all four paths are under `plugin_root/references/` and each exists.
  - `test_repo_docs_agents_wins`: the repo has `docs/agents/issue-tracker.md` → the tracker line points there; the other three point to the plugin.
  - `test_quiet_where_foresight_is_enabled`: the repo's `.claude/settings.json` is `{"enabledPlugins": {"foresight@foresight-vendored": true}}` → `context` returns `""` and `main` prints nothing.
  - `test_not_a_repo`: `repo=None` → the four lines point to the plugin.
  - `test_bad_settings_json`: `.claude/settings.json` holds `{` → text printed as for an empty repo; `main` returns 0.
  - `test_main_prints_hook_json`: run `session_start.py` as a subprocess in a temp repo with `CLAUDE_PLUGIN_ROOT` set → exit 0; stdout parses as JSON with `hookEventName == "SessionStart"`.
- [ ] **Step 2:** Run `uv run pytest tests/test_session_start.py -v`; expected: FAIL.
- [ ] **Step 3:** Write the four reference files and the hook. Every subprocess call has a timeout of 5 seconds; any exception reads as "not a repo" or "no settings".
- [ ] **Step 4:** Run the tests; expected: 6 passed. Run `python3 scripts/lint-skills.py plugins/`; expected: exit 0.
- [ ] **Step 5: Commit** `feat(zae): A SessionStart hook gives zae's skills their tracker, labels, domain docs and conventions`.

### Task 6: Pin the skills

**Files:**
- Modify: `plugins/zae/skills/` (24 new folders), `plugins/zae/vendored.json`, `plugins/zae/licenses/`, `plugins/zae/.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `plugins/zae/README.md`

**Interfaces:**
- Consumes: `zae-vendor.py add` (existing), `check` (Task 2), the hook (Task 5).

Pin with `scripts/zae-vendor.py add <upstream> <path> --ref <sha>`, one call each:

- `mattpocock/skills` at `26fa27ad68141638ee4bc87a99b37dbca79a13da`: `skills/engineering/` + `wayfinder`, `grill-with-docs`, `domain-modeling`, `prototype`, `research`, `to-spec`, `to-tickets`, `triage`, `implement`, `implement-spec`, `tdd`, `diagnosing-bugs`, `codebase-design`, `code-review`, `pr`, `wizard`; `skills/productivity/` + `grilling`, `wait-what`, `handoff`, `writing-for-agents`.
- `t3dotgg/tstack` at `1b7c50ecfdd85154180fa0282a75a7f635ea451e`: `skills/council`, `skills/babysit-pr`, `skills/leaving-pr-comments`. (`full-send` is pinned in its own change later: unchanged, it calls `sol-loop` and `file-pr`, which `zae` does not carry.)
- `obra/superpowers` at `522986dabe61efd8bee711a6ffe30df679cf6195`: `skills/receiving-code-review`.

- [ ] **Step 1:** Run the 24 `add` calls. Read every REVIEW block they print (expected: executables such as `babysit-pr/scripts/pr-wait` and `wizard`'s script) and every NOTE.
- [ ] **Step 2:** Run `python3 scripts/zae-vendor.py check`; expected: `ok: 25 vendored components match vendored.json; 0 forked; 1 of our own`.
- [ ] **Step 3:** Run `python3 scripts/lint-skills.py plugins/`; expected: exit 0 (warnings for long pinned skills are fine).
- [ ] **Step 4:** Set `zae` to `0.3.0` in `plugin.json` and `marketplace.json`, with the description "A skill stack from idea to merged pull request: Matt Pocock's skills, tstack's pull request shepherding and our own, pinned to upstream and changed one at a time" and keywords adding `workflow`, `wayfinder`, `github`. Rewrite `plugins/zae/README.md`: what the stack is, a skills table (skill, from, pinned or forked), the hook and what it prints, a line telling users to turn off the `mattpocock-skills` plugin so the same skills do not load twice, and "Managing picks" as updated in Task 4.
- [ ] **Step 5:** Run `./scripts/validate-plugins.sh` and `uv run pytest -v`; expected: both pass.
- [ ] **Step 6:** Try it in a real session: install from this checkout (`claude plugin marketplace add ./` then `claude plugin install zae@zeroae.com`), start a session in a clone of `zeroae/zae-sandbox`, and confirm the hook's block is in context and `/zae:to-tickets` names GitHub as the tracker without asking for setup.
- [ ] **Step 7: Commit** `feat(zae): Matt Pocock's, tstack's and superpowers' skills are pinned into zae`.
