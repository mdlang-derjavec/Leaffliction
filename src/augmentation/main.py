from setup import load_config, parse_args_augmentation_transformation
from augmentation.core import generate_augmentations, balance_classes
from dataset import _build_folder, count_images_by_class, get_plant_dirs

def main():
    args = parse_args_augmentation_transformation()
    config = load_config("resources/config/config.json")
    if args.path:
        output_dir = _build_folder(args.path, config['augmentation_dir'])
        generate_augmentations(args.path, output_dir)
    else:
        distribution = count_images_by_class()
        class_dirs = get_plant_dirs(
            config["output_dir"],
            config["augmentation_dir"],
        )
        counts = count_images_by_class(*class_dirs)
        balance_classes(
            counts,
            config["output_dir"],
            config['augmentation_dir'],
        )
