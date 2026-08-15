import cv2
import numpy as np


def preprocess_frame(frame):

    blurred = cv2.GaussianBlur(
        frame,
        (7, 7),
        0
    )

    hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV )

    return hsv


def build_color_mask(hsv, lower, upper):

    mask = cv2.inRange(
        hsv,
        np.array(lower),
        np.array(upper)
    )

    kernel = np.ones(
        (5, 5),
        np.uint8
    )

    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_OPEN,
        kernel
    )

    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_CLOSE,
        kernel
    )

    return mask


def find_largest_object(mask, min_area=700):

    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    largest_contour = None
    largest_area = 0

    for contour in contours:

        area = cv2.contourArea(contour)

        if area > largest_area:
            largest_area = area
            largest_contour = contour

    if largest_contour is None or largest_area < min_area:
        return None, 0

    return largest_contour, largest_area

def find_circular_object(mask, min_area=600, min_circularity=0.75):

    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    best_contour = None
    best_circularity = 0

    for contour in contours:

        area = cv2.contourArea(contour)

        if area < min_area:
            continue

        perimeter = cv2.arcLength(contour, True)

        if perimeter == 0:
            continue

        circularity = 4 * np.pi * area / (perimeter ** 2)

        if circularity > min_circularity and circularity > best_circularity:
            best_circularity = circularity
            best_contour = contour

    if best_contour is None:
        return None, 0

    return best_contour, cv2.contourArea(best_contour)
