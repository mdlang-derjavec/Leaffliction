import argparse


def parse_args_distribution_train():
    parser = argparse.ArgumentParser(
        description="Leaffliction"
    )
    parser.add_argument(
       "path",
        type=str,
        help="Path to plant directory (e.g. Apple)"
    )
    args = parser.parse_args()
    return args


def parse_args_augmentation_transformation():
    parser = argparse.ArgumentParser(
        description="Leaffliction"
    )

    parser.add_argument(
       "path",
        type=str,
        nargs = "?",
        default=None,
        help="Path to image (e.g. ./Apple/apple_healthy/image (1).JPG)"
    )
    args = parser.parse_args()
    return args
