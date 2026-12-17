#!/usr/bin/env python3
"""Reject stale or aspirational claims in generated current-state documentation."""
from __future__ import annotations

import hashlib
import re
import sys
from collections import Counter
from pathlib import Path
from docs_common import public_docs

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SPANISH_DOCS = ROOT / "es" / "docs"
PRODUCT = ROOT / "_data" / "product.yml"
CURRENT_STATE_EXCLUSIONS = {
    DOCS / "reference" / "changelog.md",
    DOCS / "reference" / "roadmap.md",
}
SPANISH_CURRENT_STATE_EXCLUSIONS = {
    SPANISH_DOCS / "reference" / "changelog.md",
    SPANISH_DOCS / "reference" / "roadmap.md",
}

FORBIDDEN_CURRENT_STATE = {
    "outdated YouTube availability": re.compile(r"Only the bundled YouTube Dev candidates|Intentional internet paths are limited to the updater"),
    "stale WTF flat-scene probability": re.compile(r"selects Flat Media with 80% probability|Media with 80% probability", re.I),
    "stale release-candidate baseline": re.compile(r"The current source/package release candidate is", re.I),
    "stale 1.1.0 publication status": re.compile(r"Spatial stage \(1\.1\.0, unpublished\)|The release is currently a local development build|public installers have not been replaced", re.I),
    "stale spatial preset count": re.compile(r"\b87/59/28\b|all 87 built-ins", re.I),
    "legacy point-and-click reference": re.compile(r"ascii[- ]point[- ]and[- ]click|point[- ](?:and[- ])?click", re.I),
    "stale 0.9.3 release posture": re.compile(r"public 0\.9\.3 release CI|Windows 0\.9\.3 artifacts", re.I),
    "stale 0.9.5 current posture": re.compile(r"Windows 0\.9\.5 artifacts|current development docs describe 0\.9\.6 on top of the released 0\.9\.5", re.I),
    "stale 0.9.6 current posture": re.compile(r"Public 0\.9\.6 (?:macOS|Windows) artifacts|Current source docs describe the \*\*0\.9\.6\*\* feature set", re.I),
    "aspirational macOS release claim": re.compile(r"public macOS release builds should be Developer ID signed", re.I),
    "unfinished-signing placeholder": re.compile(r"until (?:a|the) signing backend is (?:proven|ready)", re.I),
    "unfinished-stream placeholder": re.compile(r"hides stream mode until .*ready", re.I),
    "unfinished-MIDI placeholder": re.compile(r"physical commissioning remains incomplete|physical commissioning and broader platform validation remain follow-on work", re.I),
    "future catalog in current-state docs": re.compile(r"future bundled (?:translation )?catalog", re.I),
    "future-work section in current-state docs": re.compile(r"^##\s+(?:Future\b|Open Engineering Work\b|Known Future Work\b)", re.I | re.M),
    "future capture requirement": re.compile(r"PipeWire for future capture work", re.I),
    "future implementation presented as architecture": re.compile(r"the long-term answer for packaged stream-style", re.I),
    "translation placeholder leak": re.compile(r"ZZTOKEN|ZXQZXQ|ZXC[A-Z0-9]+ZX|BEGIN SOURCE|END SOURCE", re.I),
}

FORBIDDEN_SPANISH_CURRENT_STATE = {
    "stale WTF flat-scene probability": re.compile(r"Flat Media[^.\n]*probabilidad del 80\s*%", re.I),
    "legacy point-and-click reference": re.compile(r"ascii[- ]point[- ]and[- ]click|point[- ](?:and[- ])?click|juego.*point", re.I),
    "stale 0.9.3 release posture": re.compile(r"versión pública 0\.9\.3 CI|artefactos.*Windows 0\.9\.3", re.I),
    "stale 0.9.5 current posture": re.compile(r"artefactos.*Windows 0\.9\.5|documentos de desarrollo actuales.*0\.9\.5", re.I),
    "stale 0.9.6 current posture": re.compile(r"artefactos públicos 0\.9\.6 (?:macOS|Windows)|documentos fuente actuales.*\*\*0\.9\.6\*\*", re.I),
    "unfinished-signing placeholder": re.compile(r"hasta que se (?:pruebe|demuestre).*firma", re.I),
    "unfinished-MIDI placeholder": re.compile(r"puesta en servicio.*incompleta", re.I),
    "future-work section in current-state docs": re.compile(r"^##\s+(?:Funciones futuras|Trabajo futuro conocido|Trabajo de ingeniería abierto|Futuro)\b", re.I | re.M),
    "translation placeholder leak": re.compile(r"ZZTOKEN|ZXQZXQ|ZXC[A-Z0-9]+ZX|BEGIN SOURCE|END SOURCE|FIN DOCUMENTOS", re.I),
}

ENGLISH_RELEASE_CLAIMS = {
    "dated release baseline": re.compile(
        r"The (?:latest dated changelog entry|current release) is \*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*"
    ),
    "current docs feature set": re.compile(
        r"Current (?:source )?docs describe the \*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*"
    ),
    "overview feature baseline": re.compile(
        r"current ([0-9]+\.[0-9]+\.[0-9]+) feature baseline", re.I
    ),
    "latest verified public release": re.compile(
        r"latest verified public release are\s+([0-9]+\.[0-9]+\.[0-9]+)", re.I
    ),
    "public macOS artifacts": re.compile(
        r"Public ([0-9]+\.[0-9]+\.[0-9]+) macOS artifacts", re.I
    ),
}

SPANISH_RELEASE_CLAIMS = {
    "dated release baseline": re.compile(r"La versión actual es \*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*"),
    "current docs feature set": re.compile(
        r"documentos(?: fuente)? actuales describen.*?\*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*",
        re.I,
    ),
    "public macOS artifacts": re.compile(
        r"artefactos públicos ([0-9]+\.[0-9]+\.[0-9]+) macOS", re.I
    ),
}

REQUIRED_FEATURE_MARKERS = [
    "### Video playback",
    "### YouTube queue",
    "### Interactive 3D cells",
    "### Copy as ASCII text",
    "Visual presets, playlists, and WTF preserve your playback volume, mute, and loop settings",
    "### Native Video Sharing",
    "NDI High Bandwidth output is implemented",
    "These transports carry video only",
    "Output switches and live input connections reset on launch",
    "## Fractal Accents",
    "**Subtle Limit** starts enabled globally",
    "WTF independently adds an accent to 65% of its targets",
    "Threadlight",
    "Silver Etching",
    "Contour Silk",
    "Julia Glass",
    "Chromatic Undertow",
    "Phosphor Lace",
    "Spatial visuals and trails (1.1.0)",
    "All built-in presets start with **Space / Motion → Visual mode → Flat media**",
    "**Color → Bright output** is off by default",
    "Mandelbox Passage",
    "Phosphor Echo",
    "Twenty-one project-native palettes",
    "Tidal Glass",
    "Ember Grotto",
    "Fern After Rain",
    "Violet Dusk",
    "Color cycling",
    "Bayer 2x2/4x4/8x8 dithering",
    "custom typed ramps of up to 96 supported Unicode scalars",
    "Advanced Density preference exposes up to 900 columns",
    "ASCII World Mint",
    "ASCII City Nightshift",
    "Multiple named preset playlists",
    "Media Foundation on Windows",
    "V4L2 through the bundled local FFmpeg",
    "PNG directly to Desktop",
    "manual current-state diagnostic",
]

HOMEPAGE_MARKERS = {
    "index.md": [
        "96 built-in presets, 21 palettes",
        "Preset playlists",
        "Save a frame",
        "Built-in looks",
        "Find your look",
        "Save your own presets",
        "Latest release",
        "YouTube queue",
    ],
    "es/index.md": [
        "96 presets integrados, 21 paletas",
        "Listas de presets",
        "Guarda un fotograma",
        "Looks integrados",
        "Encuentra tu look",
        "Guarda tus propios presets",
        "Última versión",
        "cola de YouTube",
    ],
}


def relative(path: Path) -> str:
    return str(path.relative_to(ROOT))


def product_value(key: str) -> str:
    body = PRODUCT.read_text(errors="replace")
    match = re.search(rf"^\s*{re.escape(key)}:\s*[\"']?([^\"'\s]+)", body, re.MULTILINE)
    if not match:
        raise ValueError(f"could not parse {key} from {relative(PRODUCT)}")
    return match.group(1)


def audit_release_claims(
    docs_root: Path,
    exclusions: set[Path],
    patterns: dict[str, re.Pattern[str]],
    expected: str,
    errors: list[str],
) -> None:
    for path in public_docs(docs_root):
        if path in exclusions:
            continue
        body = path.read_text(errors="replace")
        for label, pattern in patterns.items():
            for match in pattern.finditer(body):
                actual = match.group(1)
                if actual != expected:
                    line = body.count("\n", 0, match.start()) + 1
                    errors.append(
                        f"{relative(path)}:{line}: {label} says {actual}; expected {expected}"
                    )


def audit_icon(expected_sha256: str, errors: list[str]) -> None:
    icon = ROOT / "assets" / "images" / "ascii-vj-remix-app-icon.png"
    if not icon.exists():
        errors.append(f"{relative(icon)} is missing")
        return

    data = icon.read_bytes()
    actual_sha256 = hashlib.sha256(data).hexdigest()
    if actual_sha256 != expected_sha256:
        errors.append(
            f"{relative(icon)} hash {actual_sha256} does not match product data {expected_sha256}"
        )
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        errors.append(f"{relative(icon)} is not a valid PNG")
        return
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (512, 512):
        errors.append(f"{relative(icon)} is {width}x{height}; expected 512x512")


def audit_tree(
    docs_root: Path,
    exclusions: set[Path],
    patterns: dict[str, re.Pattern[str]],
    errors: list[str],
) -> None:
    if not docs_root.exists():
        errors.append(f"{relative(docs_root)} directory is missing")
        return
    for path in public_docs(docs_root):
        if path in exclusions:
            continue
        body = path.read_text(errors="replace")
        for label, pattern in patterns.items():
            match = pattern.search(body)
            if match:
                line = body.count("\n", 0, match.start()) + 1
                errors.append(f"{relative(path)}:{line}: {label}")


def audit_translated_source_links(errors: list[str]) -> None:
    """Translation must retain source, attribution, and internal fragment links."""
    link = re.compile(r"\[[^\[\]\n]+\]\(([^)]+)\)")
    for english in public_docs(DOCS):
        spanish = SPANISH_DOCS / english.relative_to(DOCS)
        if not spanish.exists():
            errors.append(f"{relative(spanish)} is missing")
            continue
        expected = Counter(link.findall(english.read_text()))
        actual = Counter(
            target.removeprefix("/es") if target.startswith("/es/docs/") else target
            for target in link.findall(spanish.read_text())
        )
        if expected != actual:
            errors.append(f"{relative(spanish)}: source or internal links differ from English")


def main() -> int:
    errors: list[str] = []
    try:
        release = product_value("version")
        icon_sha256 = product_value("sha256")
    except (OSError, ValueError) as exc:
        errors.append(str(exc))
        release = ""
        icon_sha256 = ""

    shared_markers = [f"ASCII VJ Remix {release}", "3D touch", "Copy as ASCII text", "WTF", "NDI®", "Syphon"]
    for name, markers in HOMEPAGE_MARKERS.items():
        homepage = ROOT / name
        body = homepage.read_text(errors="replace")
        for marker in shared_markers + markers:
            if marker not in body:
                errors.append(f"{name}: missing current homepage marker: {marker}")
        if re.search(r"first stable desktop release|primera versión estable de escritorio|\b69\b|\b16 (?:built-in palettes|paletas integradas)\b", body):
            errors.append(f"{name}: stale 1.0.0 homepage copy")

    audit_tree(DOCS, CURRENT_STATE_EXCLUSIONS, FORBIDDEN_CURRENT_STATE, errors)
    audit_tree(
        SPANISH_DOCS,
        SPANISH_CURRENT_STATE_EXCLUSIONS,
        FORBIDDEN_SPANISH_CURRENT_STATE,
        errors,
    )
    audit_translated_source_links(errors)

    # A candidate must not silently become a published download or merged-main claim.
    product_body = PRODUCT.read_text()
    launch_target = ROOT / "_data/release_target.yml"
    if launch_target.exists():
        target = re.search(r'^version: "([0-9.]+)"', launch_target.read_text(), re.M)
        if not target or target.group(1) != release:
            errors.append("generated release does not match the configured launch target")
        for name in HOMEPAGE_MARKERS:
            body = (ROOT / name).read_text()
            if re.search(r"Coming next|Unpublished candidate|Versión candidata sin publicar|upcoming_release", body):
                errors.append(f"{name}: stale candidate marketing for the launch target")
        for docs_root in (DOCS, SPANISH_DOCS):
            for path in public_docs(docs_root):
                if re.search(r"\*\*(?:Upcoming .*unpublished candidate|Próxima versión .*candidata sin publicar)", path.read_text()):
                    errors.append(f"{relative(path)}: stale candidate banner for the launch target")
    upcoming = re.search(r'^upcoming_release:\n\s+version: "([0-9.]+)"', product_body, re.M)
    if upcoming:
        candidate = upcoming.group(1)
        revision = product_value("ref")
        if candidate == release or not re.fullmatch(r"[a-f0-9]{40}", revision):
            errors.append("candidate metadata must separate published and upcoming versions and pin a commit")
        for docs_root, notice in [(DOCS, f"Upcoming {candidate} — unpublished candidate"),
                                  (SPANISH_DOCS, f"Próxima versión {candidate} — candidata sin publicar")]:
            for path in public_docs(docs_root):
                body = path.read_text()
                if notice not in body or f"/tree/{revision}" not in body:
                    errors.append(f"{relative(path)}: missing pinned candidate scope")
                if f"/releases/download/v{candidate}/" in body or f"/releases/tag/v{candidate}" in body:
                    errors.append(f"{relative(path)}: unpublished candidate linked as a public release")
        baseline = (DOCS / "overview/changelog-baseline.md").read_text()
        if f"## Upcoming {candidate} Release Notes" not in baseline:
            errors.append("release baseline is missing separately labeled candidate notes")

    if release:
        audit_release_claims(
            DOCS,
            CURRENT_STATE_EXCLUSIONS,
            ENGLISH_RELEASE_CLAIMS,
            release,
            errors,
        )
        audit_release_claims(
            SPANISH_DOCS,
            SPANISH_CURRENT_STATE_EXCLUSIONS,
            SPANISH_RELEASE_CLAIMS,
            release,
            errors,
        )

        release_baseline = DOCS / "overview" / "changelog-baseline.md"
        baseline_body = release_baseline.read_text(errors="replace") if release_baseline.exists() else ""
        if f"## {release} Release Notes" not in baseline_body:
            errors.append(
                f"{relative(release_baseline)}: missing generated {release} release-notes heading"
            )

        features = DOCS / "overview" / "features.md"
        feature_body = features.read_text(errors="replace") if features.exists() else ""
        normalized_feature_body = re.sub(r"\s+", " ", feature_body)
        for marker in REQUIRED_FEATURE_MARKERS:
            if marker not in normalized_feature_body:
                errors.append(f"{relative(features)}: missing current feature marker: {marker}")

        spanish_features = SPANISH_DOCS / "overview" / "features.md"
        spanish_feature_body = spanish_features.read_text(errors="replace")
        for marker in ["ASCII World Mint", "ASCII City Nightshift", "Media Foundation", "V4L2",
                       "Tidal Glass", "Ember Grotto", "Fern After Rain", "Violet Dusk",
                       "Flat Media", "Bright output", "Mandelbox Passage", "Phosphor Echo",
                       "Fractal Accents", "Subtle Limit", "Threadlight", "Silver Etching",
                       "Contour Silk", "Julia Glass", "Chromatic Undertow", "Phosphor Lace",
                       "NDI® Input", "Syphon Input", "Video I/O", "NDI High Bandwidth",
                       "Cola de YouTube", "Celdas 3D interactivas", "3D touch", "Copy as ASCII text"]:
            if marker not in spanish_feature_body:
                errors.append(f"{relative(spanish_features)}: missing current feature marker: {marker}")

    if icon_sha256:
        audit_icon(icon_sha256, errors)

    if DOCS.exists():
        release_guide = DOCS / "operations" / "release.md"
        release_body = release_guide.read_text() if release_guide.exists() else ""
        for marker in ["docs/RELEASING.md", "## Evidence and Release Records", "## Published-Artifact Acceptance"]:
            if marker not in release_body:
                errors.append(f"{relative(release_guide)}: missing canonical release guide marker: {marker}")
        quickstart = DOCS / "development" / "quickstart.md"
        quickstart_body = quickstart.read_text() if quickstart.exists() else ""
        if any(marker not in quickstart_body for marker in [
            "npm ci", "## First-Time Setup", "git submodule update --init shared/dust-wave-platform",
            "npm run video-io:stage", "/docs/development/contributing/#optional-youtube-dev-package"
        ]):
            errors.append(f"{relative(quickstart)}: missing canonical contributor setup")
        for filename, markers in {
            "development/contributing.md": ["## Optional YouTube Dev package", "ASCILINE_YOUTUBE_RELEASE=1"],
            "development/shared-desktop-services.md": ["docs/SHARED_DESKTOP_MIGRATION.md", "## Shared-Service Maintenance", "platform-desktop.json"],
            "operations/testing.md": ["## Jev Development Testing", "npm test -- --offline", "platform-desktop.json", "## Spatial renderer changes", "### Audio response", "96 total / 68 accelerated / 28 explicit", "### Fractal accent regression checks", "npm run smoke:wtf", "## Native Video I/O", "npm run test:video-io-alpha", "npm run test:video-io-runtime"],
            "development/rendering-engine.md": ["## Indexed Palette Cycling", "## Spatial stage (1.1.0)", "96 total, 68 accelerated, 28 explicit Canvas", "## Fractal accents", "thirteen vec4s (208 bytes)", "## Native Video I/O", "two consecutive frame submission failures", "one WebGPU rebuild"],
            "operations/security.md": ["## Native Video Transport Boundary", "Both transports omit audio", "NDI 6.4.0 agreement", "### Opt-in private licensing pilot", "The default shipping configuration remains on the public feed."],
            "operations/release.md": ["## Native Video Runtime Packaging", "## Preparing a Candidate Without Publishing", "## Distribution notices and corresponding source", "npm run licenses:sources", "npm run check:distribution", "NDI 6.4.0 agreement"],
            "reference/commands.md": ["npm run licenses:stage", "npm run licenses:sources", "npm run check:distribution", "smoke:video-playback", "scripts/smoke_video_playback.mjs", "## TLS Trust Acceptance", "npm run test:tls", "CertDistrusted", "src-tauri/tests/tls_trust.rs",
                                      "npm run smoke:youtube", "npm run smoke:touch", "npm run smoke:ascii-copy"],
        }.items():
            path = DOCS / filename
            body = path.read_text() if path.exists() else ""
            for marker in markers:
                if marker not in body:
                    errors.append(f"{relative(path)}: missing current development marker: {marker}")
        features = DOCS / "overview" / "features.md"
        if "docs/USER_GUIDE.md" not in features.read_text():
            errors.append(f"{relative(features)}: missing canonical user guide attribution")
        roadmap = DOCS / "reference" / "roadmap.md"
        if not roadmap.exists():
            errors.append("docs/reference/roadmap.md is missing")
        else:
            body = roadmap.read_text(errors="replace")
            if "This document contains prospective work only." not in body:
                errors.append("docs/reference/roadmap.md: missing prospective-work contract")
            if re.search(r"^#{1,6}\s+.*\b0\.9\.[0-9]+\b", body, re.MULTILINE):
                errors.append("docs/reference/roadmap.md: contains a version-specific milestone heading")

    if SPANISH_DOCS.exists():
        roadmap = SPANISH_DOCS / "reference" / "roadmap.md"
        if not roadmap.exists():
            errors.append("es/docs/reference/roadmap.md is missing")
        else:
            body = roadmap.read_text(errors="replace")
            if "Este documento contiene únicamente trabajos prospectivos." not in body:
                errors.append("es/docs/reference/roadmap.md: missing prospective-work contract")
            if re.search(r"^#{1,6}\s+.*\b0\.9\.[0-9]+\b", body, re.MULTILINE):
                errors.append("es/docs/reference/roadmap.md: contains a version-specific milestone heading")

    if errors:
        print("Current-state documentation audit failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Current-state documentation audit passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
