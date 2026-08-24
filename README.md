# codex-pet-nana

A source-complete Codex pet of Nana, a chubby senior tabby, rendered in a painterly realistic style.

## Install

Copy the two runtime files into your Codex pet directory:

```bash
mkdir -p ~/.codex/pets/nana
cp pet.json spritesheet.webp ~/.codex/pets/nana/
```

Restart Codex or reload pets after installation.

## Repository layout

- `pet.json` and `spritesheet.webp` are the installable pet.
- `source/frames/` contains every accepted transparent 192×208 frame and is the editable source of truth.
- `source/canonical-base.png` is Nana's canonical identity reference for future image edits.
- `source/pet-spec.md` records identity, coloring, motion, and layout requirements.
- `previews/` contains animated previews for all nine states.
- `qa/` contains the accepted contact sheet and validation artifacts.
- `scripts/build_pet.py` deterministically rebuilds and validates the atlas.

Original personal photographs, rejected generations, temporary repairs, and debug artifacts are intentionally excluded.

## Edit and rebuild

Create a virtual environment and install Pillow:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Edit or replace frames under `source/frames/<state>/`. Keep each file 192×208 RGBA with a transparent background and preserve the required frame count.

Rebuild the runtime atlas:

```bash
python scripts/build_pet.py
```

Run the reproducibility tests:

```bash
python -m unittest discover -s tests -v
```

The tests require the rebuilt atlas to match the committed accepted atlas pixel-for-pixel.

## License

No open-source license has been selected yet. Add one before inviting third-party reuse or contributions.
