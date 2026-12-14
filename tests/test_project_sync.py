"""Repository-level checks that keep the skill package connected."""

from __future__ import annotations

import importlib
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path
from urllib.parse import unquote

import pytest

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "SKILL.md"
ARCHITECTURE = ROOT / "figures/fig-001-skill-architecture.drawio"
WRITING = ROOT / "figures/fig-002-scientific-writing.drawio"


def skill_name() -> str:
    text = SKILL.read_text(encoding="utf-8")
    match = re.search(r"\A---\n.*?^name:\s*([^\n]+)$.*?\n---\n", text, re.MULTILINE | re.DOTALL)
    assert match, "SKILL.md must contain a frontmatter name"
    return match.group(1).strip()


def test_interface_metadata_invokes_the_installed_skill() -> None:
    metadata = (ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
    assert f"${skill_name()}" in metadata


def test_portable_frontmatter_declares_supported_hosts() -> None:
    entrypoint = SKILL.read_text(encoding="utf-8")
    frontmatter = entrypoint.split("---", 2)[1]
    for host in ("OpenCode", "Codex", "Claude Code"):
        assert host in frontmatter
    for vendor_extension in ("allowed-tools:", "context:", "disable-model-invocation:"):
        assert vendor_extension not in frontmatter


def test_installer_uses_one_shared_checkout_for_all_agents(tmp_path: Path) -> None:
    installer = ROOT / "tools" / "install_skill.py"
    home = tmp_path / "home"
    project = tmp_path / "project"
    home.mkdir()
    project.mkdir()
    env = {"HOME": str(home)}

    command = [
        sys.executable,
        str(installer),
        "--scope",
        "project",
        "--project-dir",
        str(project),
        "--agents",
        "all",
        "--apply",
    ]
    result = subprocess.run(
        command,
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    shared = project / ".agents" / "skills" / skill_name()
    claude = project / ".claude" / "skills" / skill_name()
    assert shared.is_symlink() and shared.resolve() == ROOT
    assert claude.is_symlink() and claude.resolve() == ROOT
    assert not (project / ".opencode" / "skills" / skill_name()).exists()

    repeated = subprocess.run(
        command,
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert repeated.returncode == 0, repeated.stderr
    assert "No changes needed." in repeated.stdout


def test_installer_is_dry_run_first_and_refuses_conflicts(tmp_path: Path) -> None:
    installer = ROOT / "tools" / "install_skill.py"
    project = tmp_path / "project"
    conflict = project / ".opencode" / "skills" / skill_name()
    conflict.mkdir(parents=True)

    dry_run = subprocess.run(
        [
            sys.executable,
            str(installer),
            "--scope",
            "project",
            "--project-dir",
            str(project),
            "--agents",
            "claude",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert dry_run.returncode == 0
    assert not (project / ".claude").exists()

    conflict_result = subprocess.run(
        [
            sys.executable,
            str(installer),
            "--scope",
            "project",
            "--project-dir",
            str(project),
            "--agents",
            "opencode",
            "--apply",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert conflict_result.returncode == 2
    assert "destination already exists" in conflict_result.stderr


def test_installer_refuses_a_project_dir_inside_the_checkout() -> None:
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools" / "install_skill.py"),
            "--scope",
            "project",
            "--project-dir",
            str(ROOT / "figures"),
            "--agents",
            "claude",
            "--apply",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "inside itself" in result.stderr
    assert not (ROOT / "figures" / ".claude").exists()


def test_pre_commit_checks_staged_markdown_and_link_targets(tmp_path: Path) -> None:
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    for name in ("check_markdown.py", "research_contract.py"):
        shutil.copy(ROOT / "scripts" / name, scripts / name)
    subprocess.run(["git", "add", "scripts"], cwd=tmp_path, check=True)
    subprocess.run(
        ["git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
         "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgSign=false", "commit", "-qm", "Add checker"],
        cwd=tmp_path, check=True,
    )

    guide = tmp_path / "user guide.md"
    target = tmp_path / "target.md"
    guide.write_text("# Guide\n\n[Target](target.md)\n", encoding="utf-8")
    subprocess.run(["git", "add", guide.name], cwd=tmp_path, check=True)
    guide.write_text("# Guide\n", encoding="utf-8")
    target.write_text("# Target\n", encoding="utf-8")

    hook = ROOT / "hooks" / "pre-commit"
    failed = subprocess.run([hook], cwd=tmp_path, capture_output=True, text=True, check=False)
    assert failed.returncode == 1
    assert "broken-link" in failed.stdout

    subprocess.run(["git", "add", target.name], cwd=tmp_path, check=True)
    target.unlink()
    subprocess.run([hook], cwd=tmp_path, check=True)


def test_synthetic_evidence_guidance_distinguishes_inputs_from_plumbing() -> None:
    for relative, plumbing in (
        ("SKILL.md", "synthetic plumbing"),
        ("references/analysis-and-statistics.md", "analysis plumbing"),
        ("references/ethics-integrity-and-policy.md", "synthetic plumbing"),
    ):
        text = (ROOT / relative).read_text(encoding="utf-8").casefold()
        assert plumbing in text, relative
        assert "synthetic input" in text, relative
    ethics = (ROOT / "references" / "ethics-integrity-and-policy.md").read_text(
        encoding="utf-8"
    )
    assert "Keep synthetic or mock data visibly ineligible" not in ethics


def test_truth_state_chain_is_synchronized(monkeypatch: pytest.MonkeyPatch) -> None:
    skill_text = SKILL.read_text(encoding="utf-8")
    match = re.search(r"NOT_ASSESSED(?: → [A-Z_]+)+", skill_text)
    assert match, "SKILL.md must state the truth-state chain"
    chain = match.group(0)
    assert chain in (ROOT / "README.md").read_text(encoding="utf-8")
    contract_doc = (ROOT / "references" / "research-contract-and-state.md").read_text(encoding="utf-8")
    states = [part.strip() for part in chain.split("→")]
    for state in states:
        assert f"`{state}`" in contract_doc, f"contract reference omits state {state}"
    monkeypatch.syspath_prepend(str(ROOT / "scripts"))
    contract = importlib.import_module("research_contract")
    serialized = {state.lower() for state in states} | {"blocked", "dropped"}
    assert serialized == set(contract.VALID_STATUSES)


def test_all_references_are_routed_from_the_entrypoint() -> None:
    entrypoint = SKILL.read_text(encoding="utf-8")
    for path in sorted((ROOT / "references").glob("*.md")):
        relative = path.relative_to(ROOT).as_posix()
        assert relative in entrypoint, f"unrouted reference: {relative}"


def test_writing_cases_are_individually_reachable_on_demand() -> None:
    references = ROOT / "references"
    library = references / "writing-cases"
    selector = library / "index.md"
    cases = set(library.glob("*.md")) - {selector}

    def library_links(source: Path) -> list[Path]:
        targets = re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)", source.read_text(encoding="utf-8"))
        paths = ((source.parent / target).resolve() for target in targets)
        return [path for path in paths if path.parent == library]

    # A local rewrite can reach any example without going through a manuscript guide.
    for guide in (SKILL, references / "paper-writing.md", references / "manuscript-revision.md"):
        assert library_links(guide) == [selector], guide
    routes = library_links(selector)
    assert cases and set(routes) == cases and len(routes) == len(cases)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"{len(cases)} cases" in readme
    assert "(references/writing-cases/index.md)" in readme
    for case in cases:
        # A selected case should work in isolation, without opening another local file.
        links = re.findall(r"\]\(([^)]+)\)", case.read_text(encoding="utf-8"))
        assert links and all(link.startswith("https://") for link in links), case


def test_all_helpers_and_assets_are_discoverable_from_instructions() -> None:
    instruction_files = [SKILL, *(ROOT / "references").glob("*.md")]
    instructions = "\n".join(path.read_text(encoding="utf-8") for path in instruction_files)
    scripts = sorted((ROOT / "scripts").glob("*.py"))
    for path in scripts:
        relative = path.relative_to(ROOT).as_posix()
        if path.read_bytes().startswith(b"#!"):
            assert relative in instructions, f"undiscoverable executable helper: {relative}"
        else:
            consumers = "\n".join(
                candidate.read_text(encoding="utf-8") for candidate in scripts if candidate != path
            )
            assert path.stem in consumers, f"unreferenced internal helper: {relative}"

    for path in sorted((ROOT / "assets").iterdir()):
        if not path.is_file():
            continue
        relative = path.relative_to(ROOT).as_posix()
        assert relative in instructions, f"undiscoverable skill resource: {relative}"


def test_executables_share_one_runtime_contract(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.syspath_prepend(str(ROOT / "scripts"))
    contract = importlib.import_module("research_contract")
    audit = importlib.import_module("audit_research")
    capture = importlib.import_module("capture_run")
    markdown = importlib.import_module("check_markdown")
    office = importlib.import_module("check_office")
    state = importlib.import_module("research_state")
    drawio = importlib.import_module("validate_drawio")

    assert state.VALID_STATUSES is contract.VALID_STATUSES
    assert audit.EMPIRICAL_TYPES is contract.EMPIRICAL_TYPES
    assert capture.MAX_HASH_BYTES is contract.MAX_HASH_BYTES
    assert markdown.PLACEHOLDERS is contract.PLACEHOLDERS
    assert office.PLACEHOLDERS is contract.PLACEHOLDERS
    assert drawio.PLACEHOLDERS is contract.PLACEHOLDERS


def test_architecture_inventory_matches_the_skill() -> None:
    cells = ET.parse(ARCHITECTURE).iterfind(".//mxCell[@vertex='1']")
    labels = {cell.attrib["id"]: re.sub(r"<[^>]+>", " ", cell.attrib["value"]) for cell in cells}
    for path in sorted((ROOT / "scripts").glob("*.py")):
        assert path.name in labels["scripts"], f"architecture figure omits helper: {path.name}"
    playbooks = list((ROOT / "references").glob("*.md"))
    assert f"{len(playbooks)} reference playbooks" in labels["references"]
    assert "companion" in labels["references"].lower()
    gates = (ROOT / "references/quality-gates.md").read_text(encoding="utf-8")
    gate_names = re.findall(r"^\d+\. [^\n:]+ gate:", gates, re.MULTILINE)
    assert gate_names and f"{len(gate_names)} gates" in labels["step-gate"]
    chains = re.findall(r"(?:NOT_ASSESSED|PROPOSED)(?: → [A-Z_]+)+", SKILL.read_text(encoding="utf-8"))
    assert len(chains) == 2
    for chain in chains:
        assert chain in labels["truth-states"]


def diagram_edges(path: Path) -> set[tuple[str, str]]:
    return {
        (edge.attrib["source"], edge.attrib["target"])
        for edge in ET.parse(path).iterfind(".//mxCell[@edge='1']")
    }


def test_passage_edits_can_bypass_examples_and_research_gates() -> None:
    assert diagram_edges(ARCHITECTURE) == {
        ("router", "passage"), ("passage", "return-text"),
        ("passage", "writing-cases"), ("writing-cases", "return-text"),
        ("router", "step-classify"), ("step-classify", "references"),
        ("references", "step-gate"),
    }


def test_writing_figure_checks_direct_unmatched_and_matched_edits() -> None:
    assert {
        ("question", "direct"), ("direct", "check"),
        ("question", "selector"), ("selector", "check"),
        ("selector", "case"), ("case", "check"),
    } <= diagram_edges(WRITING)


def embedded_png_source(png: Path) -> str:
    # Desktop -e stores URL-encoded XML in a compressed PNG text chunk.
    data = png.read_bytes()
    assert data.startswith(b"\x89PNG\r\n\x1a\n")
    marker = b"zTXtmxGraphModel\x00\x00"
    offset = data.find(marker)
    assert offset >= 0, f"Re-export {png.name} with -e"
    length = int.from_bytes(data[offset - 4:offset], "big")
    compressed = data[offset + len(marker):offset + 4 + length]
    inflater = zlib.decompressobj()
    encoded = inflater.decompress(compressed, 8 * 1024 * 1024)
    assert inflater.eof, f"Invalid or oversized diagram in {png.name}"
    return unquote(encoded.decode("utf-8"))


def diagram_cells(xml: str) -> str:
    # SVG export changes editor settings such as page visibility and grid.
    cells = ET.fromstring(xml).find("./diagram/mxGraphModel/root")
    assert cells is not None
    return ET.canonicalize(ET.tostring(cells, encoding="unicode"), strip_text=True)


@pytest.mark.parametrize("source", [ARCHITECTURE, WRITING], ids=lambda path: path.stem)
def test_readme_figure_exports_match_source(source: Path) -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    svg, png = source.with_suffix(".svg"), source.with_suffix(".png")
    for artifact in (source, svg, png, source.with_suffix(".plan.md")):
        assert artifact.is_file() and f"(figures/{artifact.name})" in readme
    expected = diagram_cells(source.read_text(encoding="utf-8"))
    assert diagram_cells(ET.parse(svg).getroot().attrib["content"]) == expected, svg
    assert diagram_cells(embedded_png_source(png)) == expected, png
