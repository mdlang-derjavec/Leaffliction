from pathlib import Path

import cv2

from dataset import _validate_path

from .transform import (
    gaussian_blur,
    mask,
    roi_objects,
    analyse_obj,
    pseudo_landmarks,
)


def generate_transformations(
    image_path: Path | str,
    output_dir: Path | str,
    max_outputs: int | None = None,
) -> list[Path]:
    """Generate image transformation pipeline and save outputs."""
    image_path = _validate_path(Path(image_path))
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    img = cv2.imread(str(image_path))

    if img is None:
        raise ValueError(f"Could not read image: {image_path}")

    created_paths: list[Path] = []

    # Pipeline
    blur_img = gaussian_blur(img)
    mask_img = mask(blur_img)
    roi_img, objects, kept_mask = roi_objects(img, mask_img)
    analyze_img = analyse_obj(img, objects, kept_mask)
    landmarks_img = pseudo_landmarks(img, objects, kept_mask)

    transformations = {
        "Original": img,
        "GaussianBlur": blur_img,
        "Mask": mask_img,
        "RoiObjects": roi_img,
        "AnalyzeObject": analyze_img,
        "Pseudolandmarks": landmarks_img,
    }

    items = list(transformations.items())

    if max_outputs is not None:
        items = items[:max_outputs]

    for name, trans_img in items:
        output_path = output_dir / f"{image_path.stem}_{name}{image_path.suffix}"

        if output_path.exists():
            continue

        success = cv2.imwrite(str(output_path), trans_img)

        if not success:
            raise ValueError(f"Could not save image: {output_path}")

        created_paths.append(output_path)

    return created_paths