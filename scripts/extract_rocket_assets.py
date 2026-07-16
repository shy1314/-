from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

from PIL import Image, ImageDraw, ImageFont


ROOT = Path("extracted_game_assets/rocket_launch_refs")
SRC = ROOT / "sources"
OUT = ROOT / "sprites"
SHEETS = ROOT / "sheets"
PREVIEWS = ROOT / "previews"


Mode = Literal["sky", "sky_cloud", "rect"]


ASSETS: list[dict] = [
    {
        "name": "rocket_drill_state_01",
        "source": "launch_screen_1.jpg",
        "bbox": (250, 96, 326, 239),
        "mode": "sky",
        "pad": 4,
        "role": "rocket nose/drill flying state, no flame",
    },
    {
        "name": "rocket_body_state_02",
        "source": "launch_screen_2.jpg",
        "bbox": (247, 168, 337, 371),
        "mode": "sky",
        "pad": 4,
        "role": "rocket with fins and nozzle, partly occluded by hit bird",
    },
    {
        "name": "launch_beam_white",
        "source": "launch_screen_1.jpg",
        "bbox": (250, 219, 320, 735),
        "mode": "sky",
        "pad": 2,
        "role": "white launch trail/effect",
    },
    {
        "name": "boost_flame_cyan",
        "source": "launch_screen_2.jpg",
        "bbox": (250, 348, 337, 739),
        "mode": "sky",
        "pad": 2,
        "role": "cyan boost flame/trail effect",
    },
    {
        "name": "launcher_base_large",
        "source": "launch_screen_1.jpg",
        "bbox": (109, 758, 466, 923),
        "mode": "sky",
        "pad": 4,
        "role": "full launch pad and platform",
    },
    {
        "name": "launcher_cannon_small",
        "source": "launch_screen_2.jpg",
        "bbox": (224, 832, 351, 933),
        "mode": "sky",
        "pad": 4,
        "role": "small launcher/cannon top",
    },
    {
        "name": "bird_blue_left_01",
        "source": "launch_screen_1.jpg",
        "bbox": (99, 354, 161, 397),
        "mode": "sky",
        "pad": 3,
        "role": "bird obstacle/frame",
    },
    {
        "name": "bird_white_left_01",
        "source": "launch_screen_1.jpg",
        "bbox": (150, 402, 222, 449),
        "mode": "sky",
        "pad": 3,
        "role": "bird obstacle/frame",
    },
    {
        "name": "bird_blue_right_01",
        "source": "launch_screen_1.jpg",
        "bbox": (394, 277, 456, 323),
        "mode": "sky",
        "pad": 3,
        "role": "bird obstacle/frame",
    },
    {
        "name": "bird_blue_right_02",
        "source": "launch_screen_1.jpg",
        "bbox": (409, 584, 479, 629),
        "mode": "sky",
        "pad": 3,
        "role": "bird obstacle/frame",
    },
    {
        "name": "bird_hit_with_impact",
        "source": "launch_screen_1.jpg",
        "bbox": (265, 410, 365, 537),
        "mode": "sky",
        "pad": 4,
        "role": "bird hit impact reference",
    },
    {
        "name": "bird_blue_left_02",
        "source": "launch_screen_2.jpg",
        "bbox": (127, 479, 179, 526),
        "mode": "sky",
        "pad": 3,
        "role": "bird obstacle/frame, cropped to avoid baked speed lines",
    },
    {
        "name": "bird_tan_left_01",
        "source": "launch_screen_2.jpg",
        "bbox": (48, 605, 104, 650),
        "mode": "sky",
        "pad": 3,
        "role": "bird obstacle/frame",
    },
    {
        "name": "bird_tan_right_01",
        "source": "launch_screen_2.jpg",
        "bbox": (407, 388, 451, 415),
        "mode": "sky",
        "pad": 3,
        "role": "small bird obstacle/frame",
    },
    {
        "name": "bird_hit_close",
        "source": "launch_screen_2.jpg",
        "bbox": (304, 269, 344, 342),
        "mode": "sky",
        "pad": 3,
        "role": "bird hit/contact reference, partly occluded by rocket/text",
    },
    {
        "name": "cloud_top_right_01",
        "source": "launch_screen_1.jpg",
        "bbox": (410, 124, 572, 226),
        "mode": "sky_cloud",
        "pad": 2,
        "role": "cloud background prop",
    },
    {
        "name": "cloud_top_left_01",
        "source": "launch_screen_1.jpg",
        "bbox": (0, 220, 174, 328),
        "mode": "sky_cloud",
        "pad": 2,
        "role": "partial cloud background prop",
    },
    {
        "name": "cloud_mid_right_01",
        "source": "launch_screen_1.jpg",
        "bbox": (490, 527, 572, 609),
        "mode": "sky_cloud",
        "pad": 2,
        "role": "partial cloud background prop",
    },
    {
        "name": "cloud_top_02",
        "source": "launch_screen_2.jpg",
        "bbox": (366, 125, 501, 174),
        "mode": "sky_cloud",
        "pad": 2,
        "role": "cloud background prop",
    },
    {
        "name": "cloud_left_02",
        "source": "launch_screen_2.jpg",
        "bbox": (47, 241, 219, 323),
        "mode": "sky_cloud",
        "pad": 2,
        "role": "cloud background prop",
    },
    {
        "name": "cloud_mid_02",
        "source": "launch_screen_2.jpg",
        "bbox": (407, 543, 543, 607),
        "mode": "sky_cloud",
        "pad": 2,
        "role": "cloud background prop",
    },
    {
        "name": "cloud_low_02",
        "source": "launch_screen_2.jpg",
        "bbox": (76, 671, 183, 722),
        "mode": "sky_cloud",
        "pad": 2,
        "role": "cloud background prop",
    },
    {
        "name": "ui_button_launch_enabled",
        "source": "launch_screen_1.jpg",
        "bbox": (39, 905, 218, 1012),
        "mode": "rect",
        "pad": 0,
        "role": "reference UI button, contains baked text",
    },
    {
        "name": "ui_power_bar_full",
        "source": "launch_screen_1.jpg",
        "bbox": (237, 946, 532, 1010),
        "mode": "rect",
        "pad": 0,
        "role": "reference power bar, contains baked text/value",
    },
    {
        "name": "ui_energy_bar_top",
        "source": "launch_screen_2.jpg",
        "bbox": (407, 63, 558, 89),
        "mode": "rect",
        "pad": 0,
        "role": "energy bar reference",
    },
    {
        "name": "ui_button_boost",
        "source": "launch_screen_2.jpg",
        "bbox": (433, 772, 559, 902),
        "mode": "rect",
        "pad": 0,
        "role": "reference boost button, contains baked text",
    },
    {
        "name": "background_sky_clean_01",
        "source": "launch_screen_1.jpg",
        "bbox": (0, 111, 572, 891),
        "mode": "rect",
        "pad": 0,
        "role": "sky background reference strip with clouds and baked gameplay objects",
    },
]


def color_dist(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return sum((a[i] - b[i]) ** 2 for i in range(3)) ** 0.5


def is_sky_like(px: tuple[int, int, int]) -> bool:
    r, g, b = px
    return b > 145 and g > 95 and b - r > 25 and r < 190


def make_transparent_sky(im: Image.Image, mode: Mode) -> Image.Image:
    rgba = im.convert("RGBA")
    pix = rgba.load()
    w, h = rgba.size

    if mode == "sky_cloud":
        for y in range(h):
            for x in range(w):
                r, g, b, a = pix[x, y]
                if is_sky_like((r, g, b)):
                    pix[x, y] = (r, g, b, 0)
        return rgba

    # Row-aware sky keying works better on these vertical gradient screenshots
    # than one fixed chroma key.
    for y in range(h):
        samples: list[tuple[int, int, int]] = []
        for x in range(min(8, w)):
            samples.append(rgba.getpixel((x, y))[:3])
        for x in range(max(0, w - 8), w):
            samples.append(rgba.getpixel((x, y))[:3])
        bg = tuple(int(sum(c[i] for c in samples) / len(samples)) for i in range(3))

        for x in range(w):
            r, g, b, a = pix[x, y]
            px = (r, g, b)
            if color_dist(px, bg) < 36 or (is_sky_like(px) and color_dist(px, bg) < 76):
                pix[x, y] = (r, g, b, 0)

    return rgba


def trim_alpha(im: Image.Image, pad: int) -> Image.Image:
    alpha = im.getchannel("A")
    bbox = alpha.getbbox()
    if not bbox:
        return im
    l, t, r, b = bbox
    l = max(0, l - pad)
    t = max(0, t - pad)
    r = min(im.width, r + pad)
    b = min(im.height, b + pad)
    return im.crop((l, t, r, b))


def checker(size: tuple[int, int], cell: int = 12) -> Image.Image:
    w, h = size
    im = Image.new("RGB", size, (230, 230, 230))
    draw = ImageDraw.Draw(im)
    for y in range(0, h, cell):
        for x in range(0, w, cell):
            if (x // cell + y // cell) % 2:
                draw.rectangle((x, y, x + cell - 1, y + cell - 1), fill=(200, 200, 200))
    return im


def save_sheet(names: list[str], out_name: str, cell: int = 128) -> None:
    imgs = [Image.open(OUT / f"{name}.png").convert("RGBA") for name in names]
    cols = min(4, len(imgs))
    rows = (len(imgs) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * cell, rows * cell), (0, 0, 0, 0))
    for i, im in enumerate(imgs):
        scale = min((cell - 12) / im.width, (cell - 12) / im.height, 1.0)
        nw = max(1, int(im.width * scale))
        nh = max(1, int(im.height * scale))
        resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
        x = (i % cols) * cell + (cell - nw) // 2
        y = (i // cols) * cell + (cell - nh) // 2
        sheet.alpha_composite(resized, (x, y))
    sheet.save(SHEETS / out_name)


def save_preview(manifest: list[dict]) -> None:
    thumbs: list[tuple[str, Image.Image]] = []
    for item in manifest:
        path = Path(item["file"])
        im = Image.open(path).convert("RGBA")
        scale = min(120 / im.width, 96 / im.height, 1.0)
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.Resampling.LANCZOS)
        thumbs.append((item["name"], im))

    cols = 4
    cell_w, cell_h = 180, 140
    rows = (len(thumbs) + cols - 1) // cols
    preview = checker((cols * cell_w, rows * cell_h))
    draw = ImageDraw.Draw(preview)
    font = ImageFont.load_default()
    for i, (name, im) in enumerate(thumbs):
        cx = (i % cols) * cell_w
        cy = (i // cols) * cell_h
        x = cx + (cell_w - im.width) // 2
        y = cy + 8
        preview.paste(im, (x, y), im)
        draw.text((cx + 8, cy + 108), name[:26], fill=(20, 20, 20), font=font)
    preview.save(PREVIEWS / "asset_contact_sheet.png")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    SHEETS.mkdir(parents=True, exist_ok=True)
    PREVIEWS.mkdir(parents=True, exist_ok=True)

    manifest: list[dict] = []
    for spec in ASSETS:
        src_path = SRC / spec["source"]
        base = Image.open(src_path).convert("RGB")
        crop = base.crop(spec["bbox"])
        mode: Mode = spec["mode"]
        if mode == "rect":
            out = crop.convert("RGBA")
        else:
            out = make_transparent_sky(crop, mode)
            out = trim_alpha(out, spec["pad"])

        file_path = OUT / f"{spec['name']}.png"
        out.save(file_path)
        manifest.append(
            {
                "name": spec["name"],
                "file": str(file_path.as_posix()),
                "source": spec["source"],
                "source_bbox_xyxy": spec["bbox"],
                "size": out.size,
                "mode": mode,
                "role": spec["role"],
            }
        )

    save_sheet(
        [
            "bird_blue_left_01",
            "bird_white_left_01",
            "bird_blue_right_01",
            "bird_blue_right_02",
            "bird_hit_with_impact",
            "bird_blue_left_02",
            "bird_tan_left_01",
            "bird_tan_right_01",
            "bird_hit_close",
        ],
        "bird_reference_sheet.png",
    )
    save_sheet(
        [
            "rocket_drill_state_01",
            "rocket_body_state_02",
            "launch_beam_white",
            "boost_flame_cyan",
            "launcher_base_large",
            "launcher_cannon_small",
        ],
        "rocket_launcher_reference_sheet.png",
        cell=192,
    )

    (ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    notes = [
        "# Rocket Launch Screenshot Asset Extraction",
        "",
        "These PNGs are deterministic crops from the two supplied screenshots.",
        "Objects were separated with approximate sky-background removal where possible.",
        "",
        "Production notes:",
        "- UI images still contain baked Chinese text and should be treated as visual references unless your game uses the same text.",
        "- Hit birds include some baked impact fragments because the screenshot has the collision effect merged into the bird.",
        "- Background strips are reference material, not clean tileable backgrounds.",
        "- For final production animation, redraw or generate clean per-action sheets from these references.",
    ]
    (ROOT / "README.md").write_text("\\n".join(notes) + "\\n", encoding="utf-8")
    save_preview(manifest)


if __name__ == "__main__":
    main()
