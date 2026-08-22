from pathlib import Path
from dataset import IMAGE_EXTENSIONS, _get_images
from .generate import generate_augmentations


def balance_classes(
    counts: dict[str, dict[str, int]],
    original_img_dir: Path | str,
    augmented_dir: Path | str,
    augmentations_per_image: int = 6,
    hard_limit: int = 3500,
) -> None:
    """Balance all classes by generating missing augmentations."""
    original_img_dir = Path(original_img_dir)
    augmented_dir = Path(augmented_dir)

    for plant, classes in counts.items():
        limit = _compute_limit(classes, hard_limit)
        _balance_plant(
            plant,
            classes,
            limit,
            original_img_dir,
            augmented_dir,
            augmentations_per_image,
        )


# ---------- helpers ----------


def _compute_limit(classes: dict[str, int], hard_limit: int) -> int:
    """Compute target size for a plant."""
    return min(max(classes.values()), hard_limit)


def _balance_plant(
    plant: str,
    classes: dict[str, int],
    limit: int,
    original_img_dir: Path,
    augmented_dir: Path,
    augmentations_per_image: int,
) -> None:
    """Balance all classes of a plant."""
    plant_dir = original_img_dir / plant

    for class_name, n_images in classes.items():
        missing = _compute_missing(n_images, limit)

        if missing <= 0:
            continue

        _balance_class(
            plant,
            class_name,
            n_images,
            missing,
            plant_dir,
            augmented_dir,
            augmentations_per_image,
        )


def _compute_missing(current: int, target: int) -> int:
    """Compute how many images are missing."""
    return target - current


def _balance_class(
    plant: str,
    class_name: str,
    current: int,
    missing: int,
    plant_dir: Path,
    augmented_dir: Path,
    augmentations_per_image: int,
) -> None:
    """Generate augmentations for a single class."""
    class_dir = plant_dir / class_name
    output_dir = augmented_dir / plant / class_name
    output_dir.mkdir(parents=True, exist_ok=True)

    images = _get_images(class_dir)

    if not images:
        return

    print(
        f"{plant} | {class_name}: "
        f"{current} -> {current + missing}, missing={missing}"
    )

    _generate_missing_images(
        images,
        output_dir,
        missing,
        augmentations_per_image,
    )


def _generate_missing_images(
    images: list[Path],
    output_dir: Path,
    missing: int,
    augmentations_per_image: int,
) -> None:
    """Generate exactly the missing number of images."""
    remaining = missing

    for img_path in images:
        if remaining <= 0:
            break

        max_outputs = min(remaining, augmentations_per_image)

        created = generate_augmentations(
            img_path,
            output_dir,
            max_outputs=max_outputs,
        )

        remaining -= len(created)
