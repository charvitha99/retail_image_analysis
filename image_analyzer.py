import cv2

from config import (
    MIN_WIDTH,
    MIN_HEIGHT,
    MIN_BRIGHTNESS,
    MAX_BRIGHTNESS,
    MIN_CONTRAST,
    MIN_SHARPNESS
)


def analyze_resolution(image):
    """
    Check whether the image resolution is sufficient.
    """

    height, width = image.shape[:2]

    passed = (
        width >= MIN_WIDTH and
        height >= MIN_HEIGHT
    )

    return {
        "width": width,
        "height": height,
        "passed": passed
    }


def analyze_brightness(image):
    """
    Calculate the average brightness of the image.
    """

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    brightness = gray.mean()

    if brightness < MIN_BRIGHTNESS:
        status = "TOO DARK"
        passed = False

    elif brightness > MAX_BRIGHTNESS:
        status = "TOO BRIGHT"
        passed = False

    else:
        status = "NORMAL"
        passed = True

    return {
        "brightness": brightness,
        "status": status,
        "passed": passed
    }


def analyze_contrast(image):
    """
    Calculate image contrast using standard deviation.
    """

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    contrast = gray.std()

    if contrast < MIN_CONTRAST:
        status = "LOW CONTRAST"
        passed = False

    else:
        status = "NORMAL"
        passed = True

    return {
        "contrast": contrast,
        "status": status,
        "passed": passed
    }


def analyze_blur(image):
    """
    Estimate image sharpness using Laplacian variance.

    Lower value  -> more blurry
    Higher value -> sharper
    """

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    sharpness = cv2.Laplacian(
        gray,
        cv2.CV_64F
    ).var()

    if sharpness < MIN_SHARPNESS:
        status = "BLURRY"
        passed = False

    else:
        status = "SHARP"
        passed = True

    return {
        "sharpness": sharpness,
        "status": status,
        "passed": passed
    }