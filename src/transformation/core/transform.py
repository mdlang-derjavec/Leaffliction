import cv2
import numpy as np
from plantcv import plantcv as pcv


def gaussian_blur(img: np.ndarray, blur_level: int = 2, sigma: int = 0) -> np.ndarray:
    """Apply Gaussian blur."""
    if blur_level == 1:
        kernel = (3, 3)
    elif blur_level == 2:
        kernel = (5, 5)
    else:
        kernel = (15, 15)

    return pcv.gaussian_blur(img, kernel, sigma)


def score_mask(mask_img: np.ndarray) -> float:
    """Score mask quality. Higher is better."""
    h, w = mask_img.shape[:2]
    total_area = h * w

    white_area = cv2.countNonZero(mask_img)
    area_ratio = white_area / total_area

    if area_ratio < 0.02 or area_ratio > 0.90:
        return 0.0

    contours, _ = cv2.findContours(
        mask_img,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE,
    )

    if not contours:
        return 0.0

    largest_area = max(cv2.contourArea(c) for c in contours)
    dominance = largest_area / white_area if white_area > 0 else 0
    noise_penalty = 1 / len(contours)

    return dominance + noise_penalty


def mask(img: np.ndarray) -> np.ndarray:
    """Return the best Otsu mask between light and dark object types."""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    mask_light = pcv.threshold.otsu(gray, object_type="light")
    mask_dark = pcv.threshold.otsu(gray, object_type="dark")

    score_light = score_mask(mask_light)
    score_dark = score_mask(mask_dark)

    if score_dark > score_light:
        return mask_dark

    return mask_light


def roi_objects(
    img: np.ndarray,
    mask_img: np.ndarray,
) -> tuple[np.ndarray, list[np.ndarray], np.ndarray]:
    """Find leaf objects and draw ROI/object contours."""
    contours, _ = cv2.findContours(
        mask_img,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE,
    )

    if not contours:
        raise ValueError("No objects found in mask.")

    largest = max(contours, key=cv2.contourArea)
    kept_mask = np.zeros(mask_img.shape, dtype=np.uint8)
    cv2.drawContours(kept_mask, [largest], -1, 255, thickness=cv2.FILLED)

    roi_img = img.copy()
    cv2.drawContours(roi_img, [largest], -1, (0, 255, 0), thickness=3)

    x, y, w, h = cv2.boundingRect(largest)
    cv2.rectangle(roi_img, (x, y), (x + w, y + h), (255, 0, 0), thickness=2)

    return roi_img, [largest], kept_mask


def analyse_obj(
    img: np.ndarray,
    objects: list[np.ndarray],
    kept_mask: np.ndarray,
) -> np.ndarray:
    """Draw basic object analysis over the image."""
    if not objects:
        raise ValueError("No objects to analyze.")

    contour = objects[0]
    output = img.copy()

    area = cv2.contourArea(contour)
    perimeter = cv2.arcLength(contour, closed=True)

    cv2.drawContours(output, [contour], -1, (0, 255, 0), thickness=3)

    x, y, _, _ = cv2.boundingRect(contour)
    cv2.putText(
        output,
        f"Area: {area:.0f}",
        (x, max(y - 30, 20)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 0, 255),
        2,
    )
    cv2.putText(
        output,
        f"Perimeter: {perimeter:.0f}",
        (x, max(y - 5, 45)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 0, 255),
        2,
    )

    return output


def pseudo_landmarks(
    img: np.ndarray,
    objects: list[np.ndarray],
    kept_mask: np.ndarray,
) -> np.ndarray:
    """Draw simple pseudolandmarks: top, bottom, left, right, center."""
    if not objects:
        raise ValueError("No objects for pseudolandmarks.")

    contour = max(objects, key=cv2.contourArea)
    output = img.copy()

    points = contour.reshape(-1, 2)

    left = tuple(points[points[:, 0].argmin()])
    right = tuple(points[points[:, 0].argmax()])
    top = tuple(points[points[:, 1].argmin()])
    bottom = tuple(points[points[:, 1].argmax()])

    moments = cv2.moments(contour)
    if moments["m00"] != 0:
        center = (
            int(moments["m10"] / moments["m00"]),
            int(moments["m01"] / moments["m00"]),
        )
    else:
        center = tuple(points.mean(axis=0).astype(int))

    for point in [left, right, top, bottom, center]:
        cv2.circle(output, point, 8, (0, 0, 255), -1)

    cv2.drawContours(output, [contour], -1, (0, 255, 0), 2)

    return output
