from pathlib import Path

from dataset import _build_folder, _get_images, _is_image_file, get_plant_dirs
from setup import load_config, parse_args_augmentation_transformation
from transformation.core import generate_transformations


def _process_image(image_path: Path, transformation_dir: str) -> None:
    """Generate transformations for one image."""
    output_dir = _build_folder(image_path, transformation_dir)
    generate_transformations(image_path, output_dir)


def _process_class_dir(class_dir: Path, transformation_dir: str) -> None:
    """Generate transformations for all images in a class folder."""
    imgs = _get_images(class_dir)

    if not imgs:
        print(f"No images found in {class_dir}")
        return

    for img in imgs:
        _process_image(Path(img), transformation_dir)


def _process_plant_dir(plant_dir: Path, transformation_dir: str) -> None:
    """Generate transformations for all class folders in a plant folder."""
    class_dirs = get_plant_dirs(plant_dir)

    for class_dir in class_dirs:
        _process_class_dir(Path(class_dir), transformation_dir)


def _find_plant_dir(plant_name: str, output_dir: str) -> Path:
    """Find a plant folder by name."""
    plant_dirs = get_plant_dirs(output_dir)

    for plant_dir in plant_dirs:
        plant_path = Path(plant_dir)

        if plant_path.name.lower() == plant_name.lower():
            return plant_path

    raise FileNotFoundError(
        f"No folder named {plant_name} in {output_dir} folder"
    )


def main() -> None:
    args = parse_args_augmentation_transformation()
    config = load_config("resources/config/config.json")

    transformation_dir = config["transformation_dir"]
    output_dir = config["output_dir"]

    if args.path:
        path = Path(args.path)

        if _is_image_file(path):
            _process_image(path, transformation_dir)
            return

        plant_dir = _find_plant_dir(args.path, output_dir)
        _process_plant_dir(plant_dir, transformation_dir)
        return

    for plant_dir in get_plant_dirs(output_dir):
        _process_plant_dir(Path(plant_dir), transformation_dir)