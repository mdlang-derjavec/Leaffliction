from pathlib import Path
from shutil import copyfileobj
from zipfile import ZipFile
from .helpers import (
    _prepare_output_dir,
    _validate_path,
    _build_plant_prefix,
    _find_plant_members,
    _is_image_file,
)

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def extract_folder(
    output_dir: Path | str,
    zip_path: Path | str,
    plant_name: str,
) -> Path:
    """Extract plant images into organized class folders."""
    output_dir = _prepare_output_dir(output_dir)
    zip_path = _validate_path(zip_path)
    plant_prefix = _build_plant_prefix(plant_name)

    with ZipFile(zip_path) as zip_file:
        members = _find_plant_members(zip_file, plant_prefix)
        extracted_root = _extract_members(
            zip_file=zip_file,
            members=members,
            output_dir=output_dir,
            plant_prefix=plant_prefix,
        )

    if extracted_root is None:
        raise RuntimeError(f"No images extracted for plant '{plant_name}'")

    return extracted_root


def _extract_members(
    zip_file: ZipFile,
    members: list[str],
    output_dir: Path,
    plant_prefix: str,
) -> Path | None:
    """Extract images into organized plant/class folders."""
    extracted_root = None

    for member in members:
        if not _is_image_file(member):
            continue

        class_folder = _find_class_folder(Path(member).parts, plant_prefix)
        plant_dir, class_dir = _build_output_folders(class_folder)

        target_dir = output_dir / plant_dir / class_dir
        target_dir.mkdir(parents=True, exist_ok=True)

        target_path = target_dir / Path(member).name
        _copy_zip_member(zip_file, member, target_path)

        if extracted_root is None:
            extracted_root = output_dir / plant_dir

    return extracted_root


# def _is_image_file(member: str) -> bool:
#     """Return True if the ZIP member is an image file."""
#     return Path(member).suffix.lower() in IMAGE_EXTENSIONS


def _find_class_folder(parts: tuple[str, ...], plant_prefix: str) -> str:
    """Return the PlantVillage class folder from path parts."""
    for part in parts:
        if part.lower().startswith(plant_prefix):
            return part

    raise RuntimeError(
        f"Could not find class folder with prefix '{plant_prefix}'"
    )


def _build_output_folders(class_folder: str) -> tuple[str, str]:
    """Build organized plant and class folder names."""
    plant_name, disease_name = class_folder.split("___", maxsplit=1)

    plant_dir = _normalize_plant_name(plant_name)
    class_dir = (
        f"{_normalize_name(plant_name)}_"
        f"{_normalize_name(disease_name)}"
    )

    return plant_dir, class_dir


def _copy_zip_member(
    zip_file: ZipFile,
    member: str,
    target_path: Path,
) -> None:
    """Copy one ZIP member to the target path."""
    with zip_file.open(member) as src, target_path.open("wb") as dst:
        copyfileobj(src, dst)


def _normalize_plant_name(name: str) -> str:
    """Normalize plant folder name."""
    return name.replace("_", " ").title().replace(" ", "_")


def _normalize_name(name: str) -> str:
    """Normalize name to snake_case."""
    return (
        name.lower()
        .replace(" ", "_")
        .replace("-", "_")
        .replace("__", "_")
    )