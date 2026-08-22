from pathlib import Path
from PIL import Image, ImageOps
from dataset import _validate_path
from .augment import (
    _crop_center,
    _shear,
    _skew,
    _distort
)

def generate_augmentations(
    image_path: Path | str,
    output_dir: Path | str,
    max_outputs: int | None = None,
) -> list[Path]:
    """Generate augmentations from an image and save them."""
    image_path = Path(image_path)
    output_dir = Path(output_dir)

    image_path = _validate_path(image_path)
    output_dir.mkdir(parents=True, exist_ok=True)

    created_paths: list[Path] = []

    with Image.open(image_path) as image:
        image = image.convert("RGB")

        augmentations = {
            "Flip": ImageOps.mirror(image),
            "Rotate": image.rotate(25, expand=True),
            "Crop": _crop_center(image),
            "Shear": _shear(image),
            "Skew": _skew(image),
            "Distortion": _distort(image),
        }

        available_items = []

        for name, aug_img in augmentations.items():
            output_path = output_dir / (
                f"{image_path.stem}_{name}{image_path.suffix}"
            )

            if not output_path.exists():
                available_items.append((aug_img, output_path))

        if max_outputs is not None:
            available_items = available_items[:max_outputs]

        for aug_img, output_path in available_items:
            aug_img.save(output_path)
            created_paths.append(output_path)

    return created_paths