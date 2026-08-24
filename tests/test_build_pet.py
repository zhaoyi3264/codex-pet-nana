import unittest
from pathlib import Path

from PIL import Image, ImageChops

from scripts.build_pet import CELL_HEIGHT, CELL_WIDTH, ROW_SPECS, build_atlas


REPO_ROOT = Path(__file__).resolve().parents[1]


class BuildPetTests(unittest.TestCase):
    def test_source_frames_build_the_accepted_atlas_exactly(self):
        built = build_atlas(REPO_ROOT / "source" / "frames")
        with Image.open(REPO_ROOT / "spritesheet.webp") as accepted_file:
            accepted = accepted_file.convert("RGBA")

        self.assertEqual((1536, 1872), built.size)
        self.assertEqual("RGBA", built.mode)
        self.assertIsNone(ImageChops.difference(built, accepted).getbbox())

    def test_required_cells_are_nonempty_and_unused_cells_are_transparent(self):
        atlas = build_atlas(REPO_ROOT / "source" / "frames")

        for row, (_, expected_count) in enumerate(ROW_SPECS):
            for column in range(8):
                bounds = (
                    column * CELL_WIDTH,
                    row * CELL_HEIGHT,
                    (column + 1) * CELL_WIDTH,
                    (row + 1) * CELL_HEIGHT,
                )
                alpha_bounds = atlas.crop(bounds).getchannel("A").getbbox()
                if column < expected_count:
                    self.assertIsNotNone(alpha_bounds, f"required cell {row},{column} is empty")
                else:
                    self.assertIsNone(alpha_bounds, f"unused cell {row},{column} is not transparent")


if __name__ == "__main__":
    unittest.main()
