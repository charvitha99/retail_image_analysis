# Retail Image Analysis Tool

## Overview

The Retail Image Analysis Tool is a Python and OpenCV-based image quality analysis system designed to evaluate retail and shelf images before they are used in a Computer Vision pipeline.

The tool analyzes an input image and checks important image-quality factors such as:

- Resolution
- Brightness
- Contrast
- Blur / Sharpness
- Overall image quality

Based on these measurements, the system identifies image-quality problems and classifies the image as **GOOD** or **NEEDS REVIEW**.

---

## Problem Statement

In a real-world retail Computer Vision system, images captured by cameras may have different quality problems.

For example:

- A camera may capture a very dark image.
- Strong lighting may cause overexposure.
- Camera movement may create motion blur.
- Low-resolution images may contain insufficient product details.
- Low contrast may make products difficult to distinguish.

Sending poor-quality images directly to a Computer Vision model can reduce detection and classification performance.

Therefore, this project performs an image-quality check before the image is passed to a Computer Vision model.

---

## Features

### 1. Resolution Analysis

Checks whether the image has sufficient width and height.

Example:

```text
Resolution: 1920 x 1080 → GOOD