from PIL import Image, ImageOps


def _crop_center(image: Image.Image) -> Image.Image:
    """Crop center and resize."""
    width, height = image.size
    margin_x = int(width * 0.1)
    margin_y = int(height * 0.1)

    cropped = image.crop(
        (
            margin_x,
            margin_y,
            width - margin_x,
            height - margin_y,
        )
    )

    return cropped.resize((width, height))


def _shear(image: Image.Image) -> Image.Image:
    """Apply shear."""
    width, height = image.size

    return image.transform(
        (width, height),
        Image.Transform.AFFINE,
        (1, 0.25, 0, 0, 1, 0),
    )


def _skew(image: Image.Image) -> Image.Image:
    """Apply skew."""
    width, height = image.size

    return image.transform(
        (width, height),
        Image.Transform.AFFINE,
        (1, 0.15, -20, 0.1, 1, -10),
    )


def _distort(image: Image.Image) -> Image.Image:
    """Apply distortion."""
    width, height = image.size

    return image.transform(
        (width, height),
        Image.Transform.QUAD,
        (
            20, 20,
            width - 20, 0,
            width, height - 20,
            0, height,
        ),
    )