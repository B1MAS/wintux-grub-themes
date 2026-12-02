"""Build the WinTux release ZIPs from the original 1920x1200 artwork."""

import argparse
from functools import lru_cache
from io import BytesIO
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parent
MODES = ("1920x1200", "1920x1080", "2560x1440", "2560x1600")


@lru_cache(maxsize=12)
def fit_png(data, width, height):
    with Image.open(BytesIO(data)) as image:
        # Fill the screen uniformly. Only the empty top/bottom margins are
        # cropped when converting the 16:10 composition to 16:9.
        fitted = ImageOps.fit(image.convert("RGB"), (width, height),
                              method=Image.Resampling.LANCZOS)
        out = BytesIO()
        fitted.save(out, format="PNG")
        return out.getvalue()


def build_theme(variant, theme_dir, mode, output):
    source = ROOT / "themes" / variant
    width, height = map(int, mode.split("x"))
    package = f"WinTux-{variant.title()}-{mode}"
    original = mode == "1920x1200"
    install_dir = theme_dir if original else f"{theme_dir}-{mode}"
    layout = source / theme_dir if original else ROOT / "layouts" / mode

    with ZipFile(output / f"{package}.zip", "w", ZIP_DEFLATED) as archive:
        for notice in sorted(source.glob("*.txt")):
            archive.write(notice, f"{package}/{notice.name}")

        script = (source / "install.sh").read_text(encoding="utf-8")
        # Keep the shared selection file so installing another variant switches themes.
        script = script.replace(f"/themes/{theme_dir}", f"/themes/{install_dir}")
        script = script.replace(f"cp -R {theme_dir}/.", f"cp -R {install_dir}/.")
        script = script.replace("GRUB_GFXMODE=1920x1200", f"GRUB_GFXMODE={mode}")
        archive.writestr(f"{package}/install.sh", script)

        prefix = f"{package}/{install_dir}"
        archive.writestr(f"{prefix}/theme.txt", (layout / "theme.txt").read_text(encoding="utf-8"))
        for font in sorted(layout.glob("*.pf2")):
            archive.write(font, f"{prefix}/{font.name}")
        for path in sorted((source / theme_dir).rglob("*.png")):
            data = path.read_bytes()
            if not original:
                data = fit_png(data, width, height)
            relpath = path.relative_to(source / theme_dir).as_posix()
            archive.writestr(f"{prefix}/{relpath}", data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="directory for the release ZIPs")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for mode in MODES:
        for variant, theme_dir in (("dragon", "wintux11-dragon"), ("tux", "wintux11")):
            build_theme(variant, theme_dir, mode, args.output)
