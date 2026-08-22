from pathlib import Path
from zipfile import ZipFile
from .prepare_data import IMAGE_EXTENSIONS


def _prepare_output_dir(output_dir: Path | str) -> Path:
    """Create and return the output directory."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def _validate_path(path: Path | str) -> Path:
    """Validate and return the path."""
    path = Path(path)

    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")

    return path


def _build_plant_prefix(plant_name: str) -> str:
    """Build the PlantVillage folder prefix."""
    plant_name = plant_name.strip().lower()

    if not plant_name:
        raise ValueError("Plant name cannot be empty")

    return f"{plant_name}___"


def _find_plant_members(zip_file: ZipFile, plant_prefix: str) -> list[str]:
    """Find ZIP members matching the plant prefix."""
    members = [
        member
        for member in zip_file.namelist()
        if _matches_plant(member, plant_prefix)
    ]

    if not members:
        raise ValueError(
            f"No folders matching prefix '{plant_prefix}' found in ZIP"
        )

    return members


def _matches_plant(member: str, plant_prefix: str) -> bool:
    """Check whether a ZIP member belongs to the requested plant."""
    return any(
        part.lower().startswith(plant_prefix)
        for part in Path(member).parts
    )

def _build_folder(
    image_path: Path | str,
    output_base_dir: str,
    input_base_dir: str = "assets/unzip_data",
) -> Path:
    """Mirror input structure inside output_base_dir."""
    image_path = Path(image_path)

    input_base = Path(input_base_dir)
    output_base = Path(output_base_dir)

    relative_path = image_path.parent.relative_to(input_base)

    output_dir = output_base / relative_path
    output_dir.mkdir(parents=True, exist_ok=True)

    return output_dir


def _get_images(class_dir: Path) -> list[Path]:
    """Retrieve valid images from a class directory."""
    return [
        img for img in class_dir.iterdir()
        if img.suffix.lower() in IMAGE_EXTENSIONS
    ]


def _is_image_file(member: str) -> bool:
    """Return True if the ZIP member is an image file."""
    return Path(member).suffix.lower() in IMAGE_EXTENSIONS

# def get_class_dirs(*base_dirs: Path | str) -> list[Path]:
#     """Return all class directories (folders containing images)."""
#     class_dirs: list[Path] = []

#     for base in base_dirs:
#         base = Path(base)

#         if not base.exists():
#             continue

#         for sub in base.rglob("*"):
#             if not sub.is_dir():
#                 continue

#             has_images = any(
#                 f.suffix.lower() in IMAGE_EXTENSIONS
#                 for f in sub.iterdir()
#                 if f.is_file()
#             )

#             if has_images:
#                 class_dirs.append(sub)

#     return class_dirs
