"""Recolour the Lego contribution graph to match the profile theme. Block shapes are untouched."""
from pathlib import Path

folder = Path("profile-3d-contrib")
svg = (folder / "profile-gitblock.svg").read_text(encoding="utf-8")

# fail the run loudly if the generator ever renames its classes
if ".cont-top-bg-1" not in svg or "</svg>" not in svg:
    raise SystemExit("profile-gitblock.svg has an unexpected format")

css = [
    ".fill-bg{fill:#15172b}.stroke-bg{stroke:#15172b}",
    ".fill-fg{fill:#ecebf5}.stroke-fg{stroke:#ecebf5}",
    ".fill-strong{fill:#ffd86b}.fill-weak{fill:#9d9ac4}.stroke-weak{stroke:#454a7d}",
    ".radar{stroke:#7fe7f2;fill:#7fe7f2}",
]
# level: (top, right, left, detail)
levels = [
    ("#262a4d", "#1b1e38", "#20233f", "#3b4070"),  # empty
    ("#7fe7f2", "#3f9ea9", "#57c2cd", "#1d5b63"),
    ("#b18cff", "#6c4fb5", "#8b6ad9", "#3b2774"),
    ("#ffb067", "#b9713a", "#dd8d4c", "#6b3d17"),
    ("#ef5a5f", "#a3343a", "#c9444a", "#5c1418"),
]
for i, (top, right, left, detail) in enumerate(levels):
    for side, colour in (("top", top), ("right", right), ("left", left)):
        css.append(f".cont-{side}-bg-{i}{{fill:{colour}}}.cont-{side}-fg-{i}{{fill:{detail}}}")

# appended last, so these rules win over the generated ones
(folder / "profile-pixel.svg").write_text(
    svg.replace("</svg>", "<style>" + "".join(css) + "</style></svg>"), encoding="utf-8"
)
