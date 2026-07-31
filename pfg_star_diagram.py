#!/usr/bin/env python3
"""The star: every system PFG runs, through one governed layer, to any assistant.

Node names are the real rows of the integrations registry in the running system,
not an illustrative selection. Positions are computed on an ellipse with a gap at
the bottom, so the outlet to the assistants has a clear channel rather than a
line crossing the ring.

Emitted as inline SVG so it stays vector in the PDF.
"""
from __future__ import annotations

import math

NAVY = "#1b2a4a"
GOLD = "#d4a843"
PF = "#582C83"
VIO = "#4C2FE0"
GREY = "#6b7280"
HAIR = "#d8dae1"

# Category colours, so the ring reads as coverage rather than as a list.
CAT = {
    "Content": "#4C2FE0", "Communication": "#2A4FA8", "CRM": "#0f7a6b",
    "Marketing": "#b8791f", "Advertising": "#b8791f", "Analytics": "#7a2f8a",
    "Creative": "#c0442f", "Media": "#c0442f", "Project": "#5a6472",
    "Finance": "#2f6b4f", "Internal app": "#5a6472", "Training": "#0f7a6b",
    "Web": "#5a6472", "Automation": "#5a6472",
}

# Eighteen of the thirty two registered systems, chosen to span every category.
SOURCES = [
    ("SharePoint", "Content"), ("OneDrive", "Content"), ("Notion", "Content"),
    ("Outlook", "Communication"), ("Teams", "Communication"), ("Gmail", "Communication"),
    ("Salesforce", "CRM"), ("SF Marketing Cloud", "Marketing"),
    ("Meta Ads", "Advertising"), ("Google Ads", "Advertising"),
    ("LinkedIn Ads", "Advertising"), ("Google Analytics 4", "Analytics"),
    ("Power BI", "Analytics"), ("Adobe Creative Cloud", "Creative"),
    ("Figma", "Creative"), ("Frame.io", "Media"), ("YouTube", "Media"),
    ("Wrike", "Project"),
]

W, H = 1000, 700
CX, CY = 500, 302
RX, RY = 372, 236
HUB_RX, HUB_RY = 132, 62

# Sources occupy 296 degrees, running from the lower left, up the left side,
# over the top and down the right. The 64 degree arc left over at the bottom is
# the outlet, so the arrow to the assistants never crosses a spoke.
START, SWEEP = 238.0, 296.0


def _pos(theta_deg: float) -> tuple[float, float]:
    t = math.radians(theta_deg)
    return CX + RX * math.cos(t), CY - RY * math.sin(t)


def svg() -> str:
    n = len(SOURCES)
    parts: list[str] = [
        f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" '
        f'font-family="Instrument Sans, Helvetica Neue, Arial, sans-serif">',
        '<defs>'
        '<linearGradient id="hub" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{PF}"/><stop offset="1" stop-color="#2a1240"/>'
        '</linearGradient>'
        f'<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        f'markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{GOLD}"/></marker>'
        '</defs>',
    ]

    # Spokes first, so every box sits on top of its own line.
    spokes, boxes = [], []
    for i, (name, cat) in enumerate(SOURCES):
        theta = START - (SWEEP * i / (n - 1))
        x, y = _pos(theta)
        colour = CAT.get(cat, GREY)

        # Stop the spoke at the hub ellipse rather than at its centre.
        dx, dy = x - CX, y - CY
        d = math.hypot(dx, dy) or 1.0
        k = 1.0 / math.hypot(math.cos(math.atan2(dy, dx)) / HUB_RX,
                             math.sin(math.atan2(dy, dx)) / HUB_RY)
        hx, hy = CX + dx / d * k, CY + dy / d * k
        spokes.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{x:.1f}" y2="{y:.1f}" '
                      f'stroke="{HAIR}" stroke-width="1.6"/>')

        bw = max(112, 7.6 * len(name) + 34)
        bh = 30
        bx, by = x - bw / 2, y - bh / 2
        boxes.append(
            f'<g><rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh}" rx="7" '
            f'fill="#ffffff" stroke="{HAIR}" stroke-width="1.2"/>'
            f'<circle cx="{bx + 14:.1f}" cy="{y:.1f}" r="4" fill="{colour}"/>'
            f'<text x="{bx + 25:.1f}" y="{y + 4.4:.1f}" font-size="14.5" fill="{NAVY}" '
            f'font-weight="600">{name}</text></g>')

    parts += spokes + boxes

    # The hub.
    parts.append(
        f'<ellipse cx="{CX}" cy="{CY}" rx="{HUB_RX + 13}" ry="{HUB_RY + 13}" '
        f'fill="none" stroke="{GOLD}" stroke-width="1.3" stroke-dasharray="3 5" opacity=".85"/>'
        f'<ellipse cx="{CX}" cy="{CY}" rx="{HUB_RX}" ry="{HUB_RY}" fill="url(#hub)"/>'
        f'<text x="{CX}" y="{CY - 16}" text-anchor="middle" font-size="17.5" fill="#ffffff" '
        f'font-weight="800" letter-spacing="1.2">AI GOVERNANCE</text>'
        f'<text x="{CX}" y="{CY + 5}" text-anchor="middle" font-size="17.5" fill="#ffffff" '
        f'font-weight="800" letter-spacing="1.2">LAYER</text>'
        f'<text x="{CX}" y="{CY + 28}" text-anchor="middle" font-size="12.5" fill="#FCE300">'
        f'classify &#183; enforce policy &#183; record</text>'
        f'<text x="{CX}" y="{CY + 45}" text-anchor="middle" font-size="11.5" fill="#cbb8e6">'
        f'one container, your infrastructure</text>')

    # The outlet, straight down through the gap in the ring.
    oy = 566
    parts.append(
        f'<line x1="{CX}" y1="{CY + HUB_RY + 15}" x2="{CX}" y2="{oy - 34}" '
        f'stroke="{GOLD}" stroke-width="3.4" marker-end="url(#ar)"/>'
        f'<rect x="{CX + 14}" y="{CY + HUB_RY + 34}" width="292" height="22" rx="4" '
        f'fill="#ffffff" opacity=".92"/>'
        f'<text x="{CX + 22}" y="{CY + HUB_RY + 50}" font-size="12.5" fill="{GREY}" '
        f'font-style="italic">one governed interface, not one per tool</text>')

    # The assistants.
    chips = [("Claude", "connected and verified today", True),
             ("ChatGPT", "same interface, when enabled", False),
             ("Microsoft Copilot", "same interface, when enabled", False)]
    cw, gap = 258, 18
    total = len(chips) * cw + (len(chips) - 1) * gap
    x0 = CX - total / 2
    for i, (label, sub, live) in enumerate(chips):
        bx = x0 + i * (cw + gap)
        fill = "#fdfcf8" if live else "#ffffff"
        stroke = GOLD if live else HAIR
        parts.append(
            f'<rect x="{bx:.1f}" y="{oy}" width="{cw}" height="60" rx="9" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{2 if live else 1.2}"/>'
            f'<text x="{bx + cw / 2:.1f}" y="{oy + 26}" text-anchor="middle" font-size="16.5" '
            f'fill="{NAVY}" font-weight="700">{label}</text>'
            f'<text x="{bx + cw / 2:.1f}" y="{oy + 45}" text-anchor="middle" font-size="12" '
            f'fill="{GREY}">{sub}</text>')

    parts.append(
        f'<text x="{CX}" y="{oy + 82}" text-anchor="middle" font-size="12.5" fill="{GREY}">'
        f'Model Context Protocol, an open standard. The layer is not tied to one vendor, '
        f'and neither are you.</text>')

    parts.append("</svg>")
    return "".join(parts)


if __name__ == "__main__":
    import pathlib
    p = pathlib.Path(__file__).parent / "star.svg"
    p.write_text(svg(), encoding="utf-8")
    print(p, len(svg()), "bytes")
