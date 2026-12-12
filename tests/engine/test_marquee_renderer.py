"""Unit tests for headless LED marquee rendering in `dmd_gif_converter`."""

from __future__ import annotations

import io
import subprocess
import sys
from pathlib import Path

from dmd_gif_converter import (
    DmdMediaProcessor,
    MarqueeRenderConfig,
    choose_auto_marquee_mode,
    is_valid_marquee_binary,
    render_marquee_bytes,
    render_static_marquee_png_bytes,
)
from PIL import Image, ImageDraw


def _make_png_bytes(width: int, height: int, fill=(255, 180, 0, 255), bg=(0, 0, 0, 0)) -> bytes:
    img = Image.new("RGBA", (width, height), bg)
    draw = ImageDraw.Draw(img)
    pad_x = max(2, width // 16)
    pad_y = max(2, height // 16)
    draw.rectangle([pad_x, pad_y, width - pad_x - 1, height - pad_y - 1], fill=fill)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def test_auto_marquee_thresholds_keep_compact_logos_static_and_scroll_tall_posters():
    # Compact & square logos (e.g. Irem M72/M92, Seibu, Gaelco, Sega System 16) stay crisp static PNGs
    assert choose_auto_marquee_mode(1.0, 128, 32) == "static_png"
    assert choose_auto_marquee_mode(1.4, 128, 32) == "static_png"
    assert choose_auto_marquee_mode(1.85, 128, 32) == "static_png"
    assert choose_auto_marquee_mode(3.8, 128, 32) == "static_png"
    assert choose_auto_marquee_mode(1.4, 256, 64) == "static_png"

    # Genuine portrait posters/boxart (< 0.90, or < 1.05 when poster fallback) scroll vertically
    assert choose_auto_marquee_mode(0.67, 128, 32) == "scroll_v_gif"
    assert choose_auto_marquee_mode(0.80, 256, 64) == "scroll_v_gif"
    assert choose_auto_marquee_mode(0.95, 128, 32, prefer_scroll_for_poster=True) == "scroll_v_gif"

    # Ultra-wide thin banners (> 6.6 on 128x32) scroll horizontally
    assert choose_auto_marquee_mode(7.5, 128, 32) == "scroll_h_gif"

    # TATE panel (32x128): wide logos scroll horizontally
    assert choose_auto_marquee_mode(3.0, 32, 128) == "scroll_h_gif"
    assert choose_auto_marquee_mode(0.5, 32, 128) == "static_png"


def test_render_marquee_multi_resolution_and_dark_ink_rescue():
    # 1.4:1 compact logo (previously over-scrolled when cutoff was 1.92) -> now crisp static PNG
    compact_logo = _make_png_bytes(140, 100, fill=(255, 64, 32, 255))
    res_compact = render_marquee_bytes(compact_logo, MarqueeRenderConfig(width=128, height=32))
    assert res_compact.ext == "png"
    assert res_compact.mode_used == "static_png"
    assert res_compact.frame_count == 1
    assert res_compact.valid_catalog and is_valid_marquee_binary(res_compact.data, "png")

    # 256x64 HD static logo
    wide_logo = _make_png_bytes(320, 80, fill=(40, 200, 255, 255))
    res_hd = render_marquee_bytes(wide_logo, MarqueeRenderConfig(width=256, height=64))
    assert res_hd.ext == "png"
    assert (res_hd.width, res_hd.height) == (256, 64)
    assert res_hd.valid_catalog and is_valid_marquee_binary(res_hd.data, "png")

    # Portrait 2:3 game boxart -> vertical scrolling GIF
    tall_poster = _make_png_bytes(160, 260, fill=(100, 255, 90, 255), bg=(20, 20, 80, 255))
    res_scroll = render_marquee_bytes(tall_poster, MarqueeRenderConfig(width=128, height=32))
    assert res_scroll.ext == "gif"
    assert res_scroll.mode_used == "scroll_v_gif"
    assert res_scroll.frame_count > 1
    assert res_scroll.valid_catalog and is_valid_marquee_binary(res_scroll.data, "gif")

    # Black ink on transparent background (e.g. Wikipedia/Recalbox monochrome SVG) -> rescued to bright white
    dark_logo = _make_png_bytes(240, 60, fill=(10, 10, 10, 255), bg=(0, 0, 0, 0))
    res_dark = render_marquee_bytes(dark_logo, MarqueeRenderConfig(width=128, height=32))
    assert res_dark.ext == "png"
    assert res_dark.fill_ratio > 0.25

    # Convenience static PNG helper
    static_png = render_static_marquee_png_bytes(tall_poster, width=128, height=32)
    assert static_png is not None and is_valid_marquee_binary(static_png, "png")


def test_processor_process_marquee_and_cli(tmp_path: Path):
    src = tmp_path / "seibu.png"
    src.write_bytes(_make_png_bytes(150, 100, fill=(255, 200, 0, 255)))

    out_dir = tmp_path / "out_api"
    proc = DmdMediaProcessor()
    res = proc.process_marquee(
        src,
        output_dir=out_dir,
        config=MarqueeRenderConfig(width=128, height=32),
        stem="default-seibu",
    )
    assert res.output_path == out_dir / "default-seibu.png"
    assert res.output_path.is_file()
    assert res.mode_used == "static_png"

    cli_dir = tmp_path / "out_cli"
    proc_run = subprocess.run(
        [
            sys.executable,
            "-m",
            "src.engine.conversion.cli",
            "--marquee",
            str(src),
            "--marquee-out",
            str(cli_dir),
            "--marquee-width",
            "128",
            "--marquee-height",
            "32",
        ],
        cwd=str(Path(__file__).resolve().parents[2]),
        capture_output=True,
        text=True,
        check=True,
    )
    assert proc_run.returncode == 0
    assert (cli_dir / "seibu.png").is_file()
