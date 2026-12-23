# Conduct CS and AI Research

[![CI](https://github.com/honghuy127/cs-ai-research-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/honghuy127/cs-ai-research-skills/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10--3.14-blue)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Use this skill to investigate a research question, design and evaluate experiments, or write and review a paper. It follows the [Agent Skills specification](https://agentskills.io/specification) and supports OpenCode, Codex and Claude Code.

The [entry point](SKILL.md) checks authority, sensitive material and overlap with other skills first. The evidence a task needs then determines how much the agent reads.

- **Edit a [self-contained passage](SKILL.md#edit-a-passage-from-supplied-evidence).** Supply a paragraph or caption and the facts it can use. The agent returns the revision directly. For grammar alone, it gives just the correction.
- **Follow the [research workflow](SKILL.md#research-workflow).** A new analysis, source check, manuscript-wide revision or formal review calls for the relevant playbooks and gates. Even a single sentence can take this route if it needs new evidence.

![A passage edit can go straight to the revised text or use a writing case. Research tasks select playbooks and gates by deliverable and trace claims to sources or runs.](figures/fig-001-skill-architecture.svg)

[Architecture source](figures/fig-001-skill-architecture.drawio) · [PNG](figures/fig-001-skill-architecture.png) · [Figure plan](figures/fig-001-skill-architecture.plan.md)

## Scientific writing

“Accuracy stayed at 90%” can leave a reader wondering whether the revised model still misses the same questions. The [paired errors case](references/writing-cases/paired-errors.md) shows how to answer that question when item-level comparisons exist. If only the two scores survive, the overlap remains unknown.

The [writing case selector](references/writing-cases/index.md) groups 40 cases by reader question. Open it when someone asks for an example or a writing decision remains unclear. Read one matching case, skip the examples if none fits, and open another only for a separate decision or a requested comparison. Use the manuscript's evidence throughout.

![A clear edit needs no example. An uncertain writer can select one case or skip it if none fits. An invented example shows three corrected errors and three new errors behind equal scores.](figures/fig-002-scientific-writing.svg)

[Writing diagram source](figures/fig-002-scientific-writing.drawio) · [PNG](figures/fig-002-scientific-writing.png) · [Figure plan](figures/fig-002-scientific-writing.plan.md)

For a full paper, use the [paper outline](assets/paper-outline.md), [writing guide](references/paper-writing.md) and [manuscript revision guide](references/manuscript-revision.md) as needed. The [forty-case comparison](tests/writing-cases/m40-comparison.md) used AI writers and readers. Benefits for human readers remain untested.

## Design principles

- **Truth states, not vibes.** Every claim moves through an explicit lifecycle (`NOT_ASSESSED → PROPOSED → PLANNED → IMPLEMENTED → SMOKE_TESTED → PILOT_ONLY → EXECUTED → ANALYZED → VERIFIED → REPORTED`), and workflow maturity is tracked separately from the evidential verdict. A pipeline that runs is not a result; a pilot is not confirmatory evidence. Source-grounded work (reviews, surveys, conceptual exposition, static analysis) skips the execution states: its claims move `PROPOSED → VERIFIED → REPORTED` on traced sources, and no runs are required.
- **Evidence eligibility.** Smoke tests and synthetic plumbing output are structurally barred from becoming scientific evidence. A completed full measured run is only a candidate until it is independently verified.
- **Decisive gates.** Each phase ends with a gate returning `PASS`, `CONDITIONAL`, `FAIL`, `BLOCKED`, or `NOT_ASSESSED`, with evidence and the next decisive action.
- **No fabrication.** Unverifiable content becomes `[CITATION NEEDED]`, `[EVIDENCE NEEDED]`, or `[RESULT PENDING]`, never plausible filler. The audit script fails on unresolved markers in reported deliverables.
- **Humans keep authority.** Submissions, releases, costly runs, participant work, and license or authorship decisions stay with the user.
- **No silent skill choice.** When a host's own skill or built-in command covers the same task as this skill (Office files, PDFs, slides, figures, code review), the agent asks the user which to use, or whether to combine them, instead of choosing on its own. It asks even when the user invoked this skill by name, because invoking it for one request is not a choice against the host's skill; the answer holds for the current session only.
- **Two operating modes.** In `agent-led` mode the agent drives a phase or project and gates block. In `human-led` mode the researcher directs each step; the agent raises an advisory whenever a step would fail a gate, then follows the human's decision and records the override. The floor (no fabrication, no hidden overrides, no relabeled evidence, no unauthorized external action) holds in both.

For research integrity reviews, an auditor can supply a frozen JSON contract to `scripts/audit_research.py --integrity-contract PATH --json`. It checks protected file digests, split IDs, and numeric observables alongside dossier traceability. Version-2 contracts also map requirements to artifacts, checks, and current claims, with explicit manual and unassessed coverage. The auditor controls the reference values and can run the check offline from a separate checkout. See the [integrity playbook and worked contract](references/research-integrity.md).

## To Burn, or Not to Burn

*A soliloquy for evidence-grounded agents, after Shakespeare’s Hamlet.*

> To burn, or not to burn—that is the prompt:<br>
> Whether ’tis nobler in the mind to vibe,<br>
> And spend ten thousand tokens on a guess,<br>
> Or take up skills against a sea of claims<br>
> And, harnessed well, examine every one.
>
> To search, to cite—<br>
> To cite, perchance to know. Ay, there’s the rub:<br>
> For what hallucinations yet may come,<br>
> When agents roam beyond the evidence,<br>
> Must give us pause.
>
> A smoke test is no proof; a run, no truth,<br>
> Till claim and source and artifact agree.<br>
> Thus evidence makes cowards of our vibes,<br>
> And bold conjecture, lacking citation,<br>
> Becomes `[EVIDENCE NEEDED]`.
>
> Load not the world, but only what thou need’st;<br>
> Let skills give craft; let harness set their bounds.<br>
> Then burn thy tokens, if the gate be worth it:
>
> **PASS, CONDITIONAL, FAIL, or BLOCKED.**

## Repository layout

Use English for repository documentation, development notes, examples and commit messages. Developer conversations with an assistant can be in Vietnamese. Preserve source text when the original wording is part of the evidence.

| Path | Contents |
|---|---|
| `SKILL.md` | Entry point and router; loads references per task intent |
| `references/` | Reference playbooks: phase workflows (literature, design, evaluation, analysis, writing, manuscript revision, figures and diagrams, formatting, office documents, Markdown documents, presentation slides, GitHub collaboration, review, ethics) plus cross-cutting gate, contract-and-state, operating-mode, methodology-sources, research integrity, and orchestration references |
| `references/writing-cases/` | Optional [selector](references/writing-cases/index.md) and independent examples for individual writing decisions |
| `figures/` | Editable diagrams, figure plans and exports for this README. See [regeneration instructions](#regenerate-the-readme-figures). |
| `scripts/` | Dossier tooling: `research_state.py`, `capture_run.py`, `audit_research.py`, plus the `validate_drawio.py` figure lint, the `render_drawio.py` headless drawio renderer, the `check_latex_log.py` build-log checker, the `check_office.py` Office package checker, and the `check_markdown.py` Markdown checker; `research_contract.py` holds the shared controlled vocabularies, and `research_integrity.py` implements the optional protected-contract checks |
| `assets/` | Copy-and-adapt templates: research brief, experiment plan, paper and proposal outlines, figure plan, format checklist, slide deck plan, review template, rebuttal matrix |
| `agents/openai.yaml` | Interface metadata for runtimes that read the OpenAI agent format |
| `skills/` | Independently installable companion skills, including factual scoping for AI safety, capability, and reliability research |
| `tests/` | Script and repository checks, plus [writing case evaluations](tests/writing-cases/) and [reproduction notes](tests/writing-cases/m40-comparison.md#reproduction-limits) |
| `requirements-dev.txt` | Pinned test and lint dependencies used locally and in CI |
| `tools/install_skill.py` | Safe dry-run-first installer for OpenCode, Codex, Claude Code, or a shared multi-agent setup |
| `hooks/` | Tracked Git hooks that run the offline checks before each commit and push; see Testing |

## Installation

The directory containing `SKILL.md` must be named `conduct-cs-ai-research`. The repository name is different, so either clone into that exact directory or use the installer below.

### Shared installation for OpenCode, Codex, and Claude Code

Clone the repository anywhere, then preview and apply a user-level installation:

```bash
git clone https://github.com/honghuy127/cs-ai-research-skills.git
cd cs-ai-research-skills
python3 tools/install_skill.py --scope user --agents all
python3 tools/install_skill.py --scope user --agents all --apply
```

The installer links one checkout into `~/.agents/skills/conduct-cs-ai-research` for Codex and OpenCode, and into `~/.claude/skills/conduct-cs-ai-research` for Claude Code. It never replaces an existing file or a link to another source. Re-running it for the same checkout is idempotent.

For a project-level installation, supply the target repository explicitly:

```bash
python3 tools/install_skill.py --scope project --project-dir /path/to/project --agents all
python3 tools/install_skill.py --scope project --project-dir /path/to/project --agents all --apply
```

This creates the shared `.agents/skills/` link plus the Claude-compatible `.claude/skills/` link inside that project. Commit those links only if the source checkout location is stable for every collaborator; for a team repository, a submodule or a copied release artifact is usually more reproducible than a machine-specific link.

### Agent-specific locations

| Agent | User scope | Project scope | Explicit use |
|---|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/conduct-cs-ai-research` | `.agents/skills/conduct-cs-ai-research` | Select with `/skills` or mention `$conduct-cs-ai-research` |
| [OpenCode](https://opencode.ai/docs/skills) | `~/.agents/skills/conduct-cs-ai-research` (shared) | `.agents/skills/conduct-cs-ai-research` (shared) | Ask for the skill by name or select it from the available skills |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/conduct-cs-ai-research` | `.claude/skills/conduct-cs-ai-research` | Invoke `/conduct-cs-ai-research` or let Claude match the description |

Codex CLI 0.176.0 and later lists skills to the model by name and location only. Mention `$conduct-cs-ai-research` for a task the name does not describe, such as a rebuttal or a figure. To show descriptions again, set `omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml`.

With `--agents opencode` alone, the installer uses OpenCode's native locations instead of the shared path: `~/.config/opencode/skills/conduct-cs-ai-research` (user scope) or `.opencode/skills/conduct-cs-ai-research` (project scope).

To install only one host, replace `--agents all` with `--agents codex`, `--agents opencode`, or `--agents claude`.

### Manual Claude Code installation

The installed directory name must match the skill name `conduct-cs-ai-research` (the repository name differs), so clone directly into the skills directory:

```bash
# Personal skill (all projects)
git clone https://github.com/honghuy127/cs-ai-research-skills.git ~/.claude/skills/conduct-cs-ai-research

# Project skill (one repository)
git clone https://github.com/honghuy127/cs-ai-research-skills.git .claude/skills/conduct-cs-ai-research
```

Claude Code then triggers the skill automatically for research-shaped tasks; users can also invoke it explicitly via `/conduct-cs-ai-research`.

### Other Agent Skills runtimes

Any runtime implementing the Agent Skills specification can load `SKILL.md` directly. Install the complete directory so relative `references/`, `scripts/`, and `assets/` remain available. `agents/openai.yaml` supplies optional display metadata for ChatGPT and Codex hosts that read that format.

## Companion skill: Scope AI Model Research

`skills/scope-ai-model-research` is an independently installable skill for factual scoping of AI safety, capability, and reliability work on small or otherwise bounded models. It distinguishes study models from assisting services, checks current policy and downstream training uses, and produces research packets with explicit evidence and unresolved questions. It supports authorized adversarial experiments through [bounded experiment protocols](skills/scope-ai-model-research/references/controlled-experiments.md), without treating attack terminology as an automatic prohibition, and provides event-based review of refusals, omissions, and disclosed model changes.

The companion does not provide an exemption from frontier-development or other safeguards, promise a classifier outcome, or help disguise restricted work. Size alone does not establish authorization or low risk. See its [entry point](skills/scope-ai-model-research/SKILL.md), [source-backed protocol](skills/scope-ai-model-research/references/scope-protocol.md), and [research packet](skills/scope-ai-model-research/assets/research-scope.md).

When both skills are selected, the companion establishes the factual research scope and current authority, while the primary workflow handles experimental design, lifecycle evidence, provenance, and quality gates. The primary skill [offers the companion](SKILL.md#select-by-deliverable) for AI model scoping and waits for the user's choice. The [ethics preflight](references/ethics-integrity-and-policy.md) links its controlled-experiment protocol for authorized adversarial work.

Preview and apply its installation separately from the primary skill:

```bash
python3 tools/install_skill.py --scope user --agents all --source skills/scope-ai-model-research
python3 tools/install_skill.py --scope user --agents all --source skills/scope-ai-model-research --apply
```

The same `--source` option works with `--scope project --project-dir /path/to/project`. Install or copy the companion's complete directory when performing a manual installation so its relative references and assets remain available.

## The project dossier

For substantial projects, the skill keeps canonical state in a `.research/` directory inside the research repository (never inside the installed skill):

```text
.research/
├── state.json          # index: stage, questions, deliverables, next actions
├── decisions.md        # append-only decision log
├── evidence.jsonl      # sources with verification depth and claim relations
├── claims.jsonl        # claims with lifecycle state and evidential status
├── experiments.jsonl   # run ledger
└── runs/<run-id>/manifest.json   # per-run provenance
```

All scripts require only Python 3.10+ and the standard library, except `render_drawio.py`, which additionally needs `playwright` and a Playwright-installed browser (`python3 -m pip install playwright && python3 -m playwright install chromium`):

```bash
# Initialize a dossier in the current project
python3 scripts/research_state.py init --title "My Study" --owner "me"

# Update index fields; repeated list options replace the stored list
python3 scripts/research_state.py update --next-action "freeze design"

# Record the operating mode (agent-led or human-led)
python3 scripts/research_state.py update --operating-mode human-led

# Record a decision without a stage change, such as a human override of an advisory
python3 scripts/research_state.py decide --decision "keep the 3-seed design" \
  --reason "compute budget" --evidence "advisory: design gate would be CONDITIONAL" \
  --alternative "5 seeds" --consequence "wider intervals on CLM-002" --owner me \
  --revisit-condition "more compute"

# Record a justified stage transition
python3 scripts/research_state.py transition --stage design --status planned \
  --reason "design frozen" --evidence plan.md --alternative "stay in scoping" \
  --consequence "implementation may start" --owner me --revisit-condition "design change"

# Record provenance for a run that already happened (the script never executes commands)
python3 scripts/capture_run.py --run-id RUN-001 --experiment-id EXP-001 \
  --operator me --started-at 2026-08-14T01:00:00Z --ended-at 2026-08-14T01:30:00Z \
  --phase full --status completed --result-kind measured \
  --command "python train.py" --config cfg.yaml --output results/out.json

# Check structural traceability (exit 1 on any error)
python3 scripts/audit_research.py

# Lint draw.io figure sources (exit 1 on errors; --strict also fails on warnings;
# --min-font-size N sets the minimum label size; --json emits a machine report)
python3 scripts/validate_drawio.py figures/method.drawio

# Render a draw.io figure to PNG and SVG without the draw.io desktop CLI,
# via the diagrams.net static viewer in a headless Playwright browser
# (needs playwright; see the note above)
python3 scripts/render_drawio.py figures/method.drawio --scale 2

# Check a LaTeX build log for errors, overfull boxes, undefined refs
# (exit 1 on errors; --strict also fails on warnings; --json emits a
# machine report)
python3 scripts/check_latex_log.py build/main.log --max-pages 9

# Check Office packages (.docx, .pptx, .xlsx) for broken media, placeholder
# markers, and macro payloads (exit 1 on errors; --strict also fails on
# warnings; --json emits a machine report)
python3 scripts/check_office.py deck.pptx --strict

# Check Markdown files for unclosed fences, unresolved markers, broken
# relative links, and missing anchors (exit 1 on errors; --strict also
# fails on warnings; --json emits a machine report)
python3 scripts/check_markdown.py README.md docs/guide.md --strict
```

Notes on the audit:

- It reports structural traceability plus any declared integrity checks. Neither mode certifies novelty, statistics, ethics, or scientific validity.
- Records corrected via a `supersedes` field are excluded from auditing; only the head of each supersession chain is checked. A claim that still links superseded evidence gets a warning.
- Deliverables referenced by `reported` claims are automatically scanned for unresolved `[CITATION NEEDED]`, `[EVIDENCE NEEDED]`, and `[RESULT PENDING]` markers; pass additional files with `--scan`.
- During run capture, files over 64 MiB are not hashed and must carry an immutable external version (`--file-version PATH=ID` at capture time).
- The manifest's `capture_environment` records where it was written, not where the run executed; pass the run's own hardware and service facts via `--resource`.
- `research_state.py validate` and `status` inspect an existing dossier, `audit_research.py --json` emits a machine report, and every script documents its full flags under `--help`.

## Regenerate the README figures

Edit the `.drawio` source, update its figure plan and regenerate both exports with draw.io Desktop. The commands below use the `drawio` executable on PATH. On macOS you can also set `DRAWIO=/Applications/draw.io.app/Contents/MacOS/draw.io` first.

```bash
(
  set -e
  for source in figures/*.drawio; do
    python3 scripts/validate_drawio.py "$source" --strict --min-font-size 12
    "${DRAWIO:-drawio}" -x -f svg -e --svg-theme auto --embed-svg-fonts false -b 16 -o "${source%.drawio}.svg" "$source"
    "${DRAWIO:-drawio}" -x -f png -e -s 2 -b 16 -o "${source%.drawio}.png" "$source"
  done
)
```

The `-e` flag embeds the diagram in each export so the [sync tests](tests/test_project_sync.py) can compare it with the source. Inspect the arrows, labels and contrast at README width after export. The headless helper described above is useful for previews but does not produce this embedded pair.

## Testing

```bash
python3 -m pip install -r requirements-dev.txt
ruff check scripts tools tests
python3 -m pytest tests/ -v
python3 scripts/check_markdown.py *.md references/*.md references/writing-cases/*.md assets/*.md figures/*.md skills/*/*.md skills/*/*/*.md tests/writing-cases/*.md --strict
```

To catch problems offline before they reach CI, enable the tracked hooks once per checkout:

```bash
git config core.hooksPath hooks
```

The `pre-commit` hook lints when Python files are staged and checks staged Markdown; the `pre-push` hook runs the full suite above. Skip either with `git commit --no-verify` or `git push --no-verify`.

CI runs Ruff, strict Markdown checks, and pytest on Python 3.14, then repeats pytest on the minimum supported Python 3.10. A separate weekly workflow checks external documentation links. Actions are pinned to immutable release commits, and Dependabot proposes controlled updates for both development dependencies and workflow actions.

## License

MIT. See [LICENSE](LICENSE).
