"""Generate 1024x1024 Obsidian & Gold Sovereign Crown app icon for Wizard Chess 3D Sanctum."""

from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFilter


def build_icon(out_path: Path) -> None:
    size = 2048
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Rounded obsidian shield background (#090A0F)
    pad = 88
    radius = 380
    draw.rounded_rectangle(
        [pad, pad, size - pad, size - pad],
        radius=radius,
        fill=(9, 10, 15, 255),
    )

    # Subtle radial cathedral glow (#1A1E2E) centered on crest
    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(glow)
    cx, cy = size // 2, int(size * 0.48)
    for r, alpha in [(680, 38), (520, 58), (360, 74), (220, 88)]:
        gdraw.ellipse(
            [cx - r, cy - r, cx + r, cy + r],
            fill=(26, 30, 46, alpha),
        )
    glow = glow.filter(ImageFilter.GaussianBlur(70))

    # Clip glow inside rounded rect mask
    mask = Image.new("L", (size, size), 0)
    mdraw = ImageDraw.Draw(mask)
    mdraw.rounded_rectangle([pad, pad, size - pad, size - pad], radius=radius, fill=255)
    clipped_glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    clipped_glow.paste(glow, (0, 0), mask)
    img = Image.alpha_composite(img, clipped_glow)
    draw = ImageDraw.Draw(img)

    # Double brushed-gold frame (#D4AF37 outer, #8A6B1A inner)
    draw.rounded_rectangle(
        [pad + 18, pad + 18, size - pad - 18, size - pad - 18],
        radius=radius - 18,
        outline=(212, 175, 55, 235),
        width=22,
    )
    draw.rounded_rectangle(
        [pad + 64, pad + 64, size - pad - 64, size - pad - 64],
        radius=radius - 58,
        outline=(138, 107, 26, 200),
        width=10,
    )

    # Subtle octagonal sanctum halo behind crown
    halo_r = 620
    halo_pts = [
        (
            cx + halo_r * math.cos(math.radians(i * 45 + 22.5)),
            cy + 40 + halo_r * math.sin(math.radians(i * 45 + 22.5)),
        )
        for i in range(8)
    ]
    draw.polygon(halo_pts, outline=(138, 107, 26, 95), width=8)

    # Sovereign 5-point crown geometry (warm antique gold gradient layers)
    # Shadow silhouette
    crown_pts = [
        (516, 1340),  # bottom left
        (430, 790),   # far left spire
        (685, 1015),  # left valley
        (765, 675),   # inner left spire
        (930, 960),   # center-left valley
        (1024, 520),  # central king spire
        (1118, 960),  # center-right valley
        (1283, 675),  # inner right spire
        (1363, 1015), # right valley
        (1618, 790),  # far right spire
        (1532, 1340), # bottom right
    ]

    # Soft drop shadow behind crown
    shadow_layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(shadow_layer)
    sdraw.polygon([(x, y + 26) for x, y in crown_pts], fill=(0, 0, 0, 175))
    sdraw.rounded_rectangle([504, 1390, 1544, 1525], radius=36, fill=(0, 0, 0, 175))
    shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(28))
    img = Image.alpha_composite(img, shadow_layer)
    draw = ImageDraw.Draw(img)

    # Crown base body (#D4AF37) and highlight facets (#F5D77A / #8A6B1A)
    draw.polygon(crown_pts, fill=(212, 175, 55, 255))

    # Left/center illuminated facets (#F5D77A)
    left_facets = [
        [(1024, 520), (930, 960), (1024, 1340)],
        [(765, 675), (685, 1015), (860, 1340), (930, 960)],
        [(430, 790), (516, 1340), (660, 1340), (685, 1015)],
    ]
    for poly in left_facets:
        draw.polygon(poly, fill=(245, 215, 122, 170))

    # Right shaded facets (#8A6B1A)
    right_facets = [
        [(1024, 520), (1024, 1340), (1118, 960)],
        [(1283, 675), (1118, 960), (1188, 1340), (1363, 1015)],
        [(1618, 790), (1363, 1015), (1388, 1340), (1532, 1340)],
    ]
    for poly in right_facets:
        draw.polygon(poly, fill=(138, 107, 26, 125))

    # Crisp gold outline around crown body
    draw.line(crown_pts + [crown_pts[0]], fill=(250, 228, 155, 255), width=16, joint="curve")

    # Lower Sovereign plinth / brow band
    draw.rounded_rectangle(
        [504, 1384, 1544, 1516],
        radius=34,
        fill=(138, 107, 26, 255),
        outline=(245, 215, 122, 255),
        width=14,
    )
    # Upper bevel bar
    draw.rounded_rectangle(
        [528, 1396, 1520, 1446],
        radius=18,
        fill=(212, 175, 55, 240),
    )

    # Central finial diamond & cross above center spire
    diamond_cx, diamond_cy = 1024, 418
    diamond = [
        (diamond_cx, diamond_cy - 68),
        (diamond_cx + 46, diamond_cy),
        (diamond_cx, diamond_cy + 68),
        (diamond_cx - 46, diamond_cy),
    ]
    draw.polygon(diamond, fill=(245, 215, 122, 255), outline=(255, 244, 200, 255), width=8)
    # Spire tip pearls
    for px, py, r in [(430, 772, 34), (765, 656, 36), (1283, 656, 36), (1618, 772, 34)]:
        draw.ellipse(
            [px - r, py - r, px + r, py + r],
            fill=(245, 215, 122, 255),
            outline=(138, 107, 26, 255),
            width=8,
        )

    # Subtle brow-band jewels (central sapphire/gold, side ruby dots)
    jewels = [
        (1024, 1450, 32, (74, 168, 255, 255), (195, 232, 255, 255)),
        (764, 1450, 22, (204, 52, 68, 255), (255, 170, 175, 255)),
        (1284, 1450, 22, (204, 52, 68, 255), (255, 170, 175, 255)),
    ]
    for jx, jy, jr, fill_c, spec_c in jewels:
        draw.ellipse([jx - jr - 6, jy - jr - 6, jx + jr + 6, jy + jr + 6], fill=(40, 30, 12, 255))
        draw.ellipse([jx - jr, jy - jr, jx + jr, jy + jr], fill=fill_c)
        draw.ellipse([jx - jr // 2, jy - jr // 2, jx, jy], fill=spec_c)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    final = img.resize((1024, 1024), Image.Resampling.LANCZOS)
    final.save(out_path, format="PNG")
    print(f"Generated icon: {out_path} ({final.size[0]}x{final.size[1]})")


if __name__ == "__main__":
    build_icon(Path(__file__).resolve().parent.parent / "src-tauri" / "icons" / "app-icon.png")
