import cv2

from image_analyzer import (
    analyze_resolution,
    analyze_brightness,
    analyze_contrast,
    analyze_blur
)

from config import (
    MIN_WIDTH,
    MIN_HEIGHT,
    MIN_BRIGHTNESS,
    MAX_BRIGHTNESS,
    MIN_CONTRAST,
    MIN_SHARPNESS
)


def analyze_image(image_path):

    image = cv2.imread(image_path)

    if image is None:
        print("\nERROR: Could not load image.")
        print("Please check the image path.")
        return

    # Run all image quality checks
    resolution = analyze_resolution(image)
    brightness = analyze_brightness(image)
    contrast = analyze_contrast(image)
    blur = analyze_blur(image)

    # Collect problems
    problems = []

    if not resolution["passed"]:
        problems.append("LOW RESOLUTION")

    if not brightness["passed"]:
        problems.append(brightness["status"])

    if not contrast["passed"]:
        problems.append("LOW CONTRAST")

    if not blur["passed"]:
        problems.append("BLURRY")

    # ----------------------------------------
    # QUALITY REPORT
    # ----------------------------------------

    print()
    print("========================================")
    print("      RETAIL IMAGE QUALITY REPORT")
    print("========================================")

    print()
    print("Image      :", image_path)

    print(
        "Resolution :",
        f'{resolution["width"]} x {resolution["height"]}',
        "→",
        "GOOD" if resolution["passed"] else "LOW"
    )

    print(
        "Brightness :",
        f'{brightness["brightness"]:.2f}',
        "→",
        brightness["status"]
    )

    print(
        "Blur Score :",
        f'{blur["sharpness"]:.2f}',
        "→",
        blur["status"]
    )

    print(
        "Contrast   :",
        f'{contrast["contrast"]:.2f}',
        "→",
        contrast["status"]
    )

    # ----------------------------------------
    # THRESHOLDS
    # ----------------------------------------

    print()
    print("----------------------------------------")
    print("THRESHOLDS")
    print("----------------------------------------")

    print(f"Brightness : < {MIN_BRIGHTNESS} Dark")
    print(f"             > {MAX_BRIGHTNESS} Bright")
    print(f"Blur       : < {MIN_SHARPNESS} Blurry")
    print(f"Contrast   : < {MIN_CONTRAST} Low")
    print(f"Resolution : < {MIN_WIDTH} x {MIN_HEIGHT} Low")

    # ----------------------------------------
    # PROBLEMS
    # ----------------------------------------

    print()
    print("----------------------------------------")

    if problems:
        print("Problems   :", ", ".join(problems))
        print()
        print("Overall Quality : NEEDS REVIEW")
    else:
        print("Problems   : None")
        print()
        print("Overall Quality : GOOD")

    print("========================================")

    # Display image
    cv2.imshow("Retail Image Analysis", image)

    print("\nPress any key on the image window to close.")

    cv2.waitKey(0)
    cv2.destroyAllWindows()


def main():

    print("\n========================================")
    print("      RETAIL IMAGE ANALYSIS TOOL")
    print("========================================")

    image_path = input("\nEnter image path: ").strip()

    analyze_image(image_path)


if __name__ == "__main__":
    main()