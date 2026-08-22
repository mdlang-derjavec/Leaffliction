from dataset import download_dataset, extract_folder, get_plant_dirs, count_images_by_class
from setup import load_config, parse_args_distribution_train
from augmentation.core import balance_classes


def main() -> None:
    """Download and extract the requested plant dataset."""
    args = parse_args_distribution_train()

    config = load_config("resources/config/config.json")
    zip_path = download_dataset(config)

    plant_dir = extract_folder(
        output_dir=config["output_dir"],
        zip_path=zip_path,
        plant_name=args.path,
    )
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
