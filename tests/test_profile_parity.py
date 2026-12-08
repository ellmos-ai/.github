"""Contract tests for ellmos-ai tunnel organization profile parity, privacy, and integrity."""

import os
import re

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

PUBLIC_REPOS = [
    ".github",
    "FolderHome",
    "NemoFold",
    "VisionFlow",
    "bach",
    "clearance-skill",
    "cowork-protocol",
    "ellmos-ai.github.io",
    "hungrycall",
    "recludos-legacy",
    "researchcall",
    "ringedingeding",
    "rinnsal",
    "roshambo",
    "roshambo-starmap",
    "sentinel-fleet",
]

PRIVATE_REPOS = [
    "AnliegenPilot",
    "agent-launcher",
    "agent-trust-gate",
    "agents-heart",
    "ai-scripts",
    "assistant-core",
    "authority-evidence",
    "claude-bridge",
    "clearance",
    "cloud-control",
    "condition-gates",
    "convergence-reconciler",
    "decimalai-skill-eval-monitor",
    "direct-beam",
    "doc-services-history",
    "ellmos-agent-bridge",
    "ellmos-chat",
    "ellmos-code-tools",
    "ellmos-core",
    "ellmos-delegation-authority",
    "ellmos-development-system",
    "ellmos-installer",
    "ellmos-market-data",
    "ellmos-plugins",
    "ellmos-roshambo",
    "ellmos-universal-gui",
    "file-collect-sort-action",
    "foerderplaner",
    "githubbot",
    "githubbot-private-extensions",
    "mac-backup",
    "mail-connector",
    "memoryhooker-provenance",
    "ocean-resources",
    "onedrive-lock-watcher",
    "onedrive-scripts",
    "onedrive-sync-scripts",
    "paveman",
    "roblox-studio-core",
    "skills-maintainer-private",
    "steuer-suite",
    "store-packager",
    "umbruch-social-media-runner",
    "versicherungsmanager",
    "workflowhooker-provenance",
]

FORBIDDEN_PUBLIC_TERMS = [
    "within12miles",
]

SISTER_ORGS = [
    "open201miles",
    "13upto200",
    "research-line",
    "entertain-and-more",
    "um-bruch",
    "lukisch",
]


def get_file_content(relative_path: str) -> str:
    path = os.path.join(REPO_ROOT, relative_path)
    assert os.path.exists(path), f"File not found: {path}"
    with open(path, encoding="utf-8") as f:
        return f.read()


def test_markdown_fence_balance():
    """Verify all markdown files have balanced code fences."""
    md_files = [
        "README.md",
        "profile/README.md",
        "profile/README_de.md",
        "CHANGELOG.md",
        "SECURITY.md",
    ]
    for rel_path in md_files:
        content = get_file_content(rel_path)
        fence_count = len(re.findall(r"^```", content, flags=re.MULTILINE))
        assert fence_count % 2 == 0, f"Unbalanced code fences in {rel_path} (found {fence_count})"


def test_public_repo_inventory():
    """Verify all remaining public transition/archive repos are cataloged."""
    target_files = [
        "profile/README.md",
        "profile/README_de.md",
        "llms.txt",
    ]
    for rel_path in target_files:
        content = get_file_content(rel_path)
        for repo in PUBLIC_REPOS:
            assert repo.lower() in content.lower(), f'Public repo "{repo}" missing from {rel_path}'


def test_private_repo_and_forbidden_term_leak_guard():
    """Verify 0 private repos or forbidden org refs are leaked into public profile docs."""
    target_files = [
        "profile/README.md",
        "profile/README_de.md",
        "README.md",
        "llms.txt",
        "SECURITY.md",
        "CHANGELOG.md",
    ]
    for rel_path in target_files:
        content = get_file_content(rel_path)
        lowered = content.lower()
        for priv in PRIVATE_REPOS:
            pattern = re.compile(rf"(?<![a-zA-Z0-9_-]){re.escape(priv.lower())}(?![a-zA-Z0-9_-])")
            assert not pattern.search(lowered), f'Privacy leak violation: private repo "{priv}" found in {rel_path}'
        for term in FORBIDDEN_PUBLIC_TERMS:
            assert term.lower() not in lowered, f'Forbidden public term "{term}" found in {rel_path}'


def test_check_timestamp_parity():
    """Verify verification date 2026-12-08 across profile files."""
    expected_iso = "2026-12-08"
    for rel_path in ["profile/README.md", "profile/README_de.md", "README.md", "llms.txt"]:
        content = get_file_content(rel_path)
        assert expected_iso in content, f"Date {expected_iso} missing from {rel_path}"


def test_repo_counts_parity():
    """Verify repository count assertions (14 active, 2 archived, 16 total) across documents."""
    en_content = get_file_content("profile/README.md")
    assert "14 active" in en_content
    assert "16 total" in en_content

    de_content = get_file_content("profile/README_de.md")
    assert "14 aktive" in de_content
    assert "16 gesamt" in de_content

    root_content = get_file_content("README.md")
    assert "14 active" in root_content
    assert "16 total" in root_content

    llms_content = get_file_content("llms.txt")
    assert "14 active" in llms_content
    assert "16 total" in llms_content


def test_tunnel_destinations_present():
    """Verify open201miles and 13upto200 redirect targets across primary files."""
    for rel_path in ["README.md", "profile/README.md", "profile/README_de.md", "llms.txt"]:
        content = get_file_content(rel_path)
        assert "open201miles" in content, f"open201miles missing from {rel_path}"
        assert "13upto200" in content, f"13upto200 missing from {rel_path}"
        assert "mile201" in content, f"mile201 missing from {rel_path}"


def test_ecosystem_cross_linking():
    """Verify sister organization references are complete across profile READMEs."""
    for rel_path in ["profile/README.md", "profile/README_de.md"]:
        content = get_file_content(rel_path)
        for org in SISTER_ORGS:
            assert org in content, f'Sister org "{org}" missing from {rel_path}'


def test_utf8_encoding_and_umlauts():
    """Verify clean UTF-8 encoding and genuine German umlauts."""
    de_content = get_file_content("profile/README_de.md")
    assert "\ufffd" not in de_content, "Unicode replacement character (mojibake) in profile/README_de.md"
    assert "Öffentlicher" in de_content
    assert "Eigenständige" in de_content
    assert "Zugehörigkeitshinweis" in de_content


def test_security_policy_parity():
    """Verify 48h Response SLA and official contacts in SECURITY.md."""
    security_content = get_file_content("SECURITY.md")
    assert "48 hours" in security_content
    assert "security@open-bricks.org" in security_content
    assert "security@ellmos.ai" in security_content
    assert "Zero-Egress" in security_content


def test_independence_disclaimer_parity():
    """Verify non-affiliation notice with Elmos Semiconductor SE across profile READMEs."""
    notice = "not affiliated with Elmos Semiconductor SE."
    for rel_path in ["README.md", "profile/README.md", "profile/README_de.md", "llms.txt"]:
        content = get_file_content(rel_path)
        assert notice in content, f"Independence disclaimer missing from {rel_path}"
