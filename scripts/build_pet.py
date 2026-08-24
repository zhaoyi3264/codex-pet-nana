#!/usr/bin/env python3
"""Build and validate Nana's Codex pet spritesheet from editable frames."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image


CELL_WIDTH = 192
CELL_HEIGHT = 208
COLUMNS = 8
ROWS = 9
ROW_SPECS = (
    ("idle", 6),
    ("running-right", 8),
    ("running-left", 8),
    ("waving", 4),
    ("jumping", 5),
    ("failed", 8),
    ("waiting", 6),
    ("running", 6),
    ("review", 6),
)


def _load_frames(frames_root: Path, state: str, expected_count: int) -> list[Image.Image]:
    paths = sorted((frames_root / state).glob("*.png"))
    if len(paths) != expected_count:
        raise ValueError(
            f"{state}: expected {expected_count} PNG frames, found {len(paths)}"
        )

    frames = []
    for path in paths:
        with Image.open(path) as source:
            if source.mode != "RGBA":
                raise ValueError(f"{path}: expected RGBA, found {source.mode}")
            if source.size != (CELL_WIDTH, CELL_HEIGHT):
                raise ValueError(
                    f"{path}: expected {CELL_WIDTH}x{CELL_HEIGHT}, found {source.width}x{source.height}"
                )
            frames.append(source.copy())
    return frames


def build_atlas(frames_root: Path) -> Image.Image:
    """Assemble the fixed 8x9 RGBA atlas from state frame directories."""
    atlas = Image.new(
        "RGBA",
        (CELL_WIDTH * COLUMNS, CELL_HEIGHT * ROWS),
        (0, 0, 0, 0),
    )
    for row, (state, expected_count) in enumerate(ROW_SPECS):
        for column, frame in enumerate(_load_frames(frames_root, state, expected_count)):
            atlas.alpha_composite(frame, (column * CELL_WIDTH, row * CELL_HEIGHT))
    validate_atlas(atlas)
    return atlas


def validate_atlas(atlas: Image.Image) -> None:
    """Validate atlas geometry plus required and unused cell occupancy."""
    expected_size = (CELL_WIDTH * COLUMNS, CELL_HEIGHT * ROWS)
    if atlas.mode != "RGBA" or atlas.size != expected_size:
        raise ValueError(
            f"expected RGBA atlas sized {expected_size[0]}x{expected_size[1]}, "
            f"found {atlas.mode} {atlas.width}x{atlas.height}"
        )

    for row, (_, frame_count) in enumerate(ROW_SPECS):
        for column in range(COLUMNS):
            bounds = (
                column * CELL_WIDTH,
                row * CELL_HEIGHT,
                (column + 1) * CELL_WIDTH,
                (row + 1) * CELL_HEIGHT,
            )
            occupied = atlas.crop(bounds).getchannel("A").getbbox() is not None
            if column < frame_count and not occupied:
                raise ValueError(f"required atlas cell {row},{column} is empty")
            if column >= frame_count and occupied:
                raise ValueError(f"unused atlas cell {row},{column} is not transparent")


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--frames-root",
        type=Path,
        default=repo_root / "source" / "frames",
        help="directory containing one PNG directory per animation state",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=repo_root / "spritesheet.webp",
        help="output path for the lossless RGBA WebP atlas",
    )
    args = parser.parse_args()

    atlas = build_atlas(args.frames_root)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(args.output, "WEBP", lossless=True, quality=100, method=6, exact=True)
    print(f"Built and validated {args.output} ({atlas.width}x{atlas.height}, RGBA)")


if __name__ == "__main__":
    main()
