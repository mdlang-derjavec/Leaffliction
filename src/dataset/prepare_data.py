from pathlib import Path

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def count_images_by_class(*plant_dirs: Path | str) -> dict[str, dict[str, int]]:
    """Count images per class grouped by plant."""
    counts: dict[str, dict[str, int]] = {}

    for plant_dir in plant_dirs:
        plant_dir = Path(plant_dir)

        if not plant_dir.exists():
            continue

        plant_name = plant_dir.name  # Apple / Tomato

        # inicializar si no existe
        if plant_name not in counts:
            counts[plant_name] = {}

        for class_dir in plant_dir.iterdir():
            if not class_dir.is_dir():
                continue

            n_images = sum(
                1 for f in class_dir.iterdir()
                if f.suffix.lower() in IMAGE_EXTENSIONS
            )

            class_name = class_dir.name

            # acumular (importante si tenés original + augmented)
            if class_name not in counts[plant_name]:
                counts[plant_name][class_name] = 0

            counts[plant_name][class_name] += n_images

    return counts


def get_plant_dirs(*base_dirs: Path | str) -> list[Path]:
    """Return plant-level directories (e.g., Apple, Tomato)."""
    plant_dirs: list[Path] = []

    for base in base_dirs:
        base = Path(base)

        if not base.exists():
            continue

        for plant_dir in base.iterdir():
            if not plant_dir.is_dir():
                continue

            plant_dirs.append(plant_dir)

    return plant_dirs
