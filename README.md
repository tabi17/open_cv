# OpenCV Football Tracking & Computer Vision

A hands-on computer vision project built with **Python and OpenCV**, developed progressively from basic image processing to real-time football detection, tracking, motion analysis, camera geometry, filtering, and YOLO-based object detection.

The main goal is to detect a football from an **RGB camera** and estimate its **position, movement, velocity, and trajectory** relative to the camera, with the longer-term objective of predicting its next movement.

---

## Project Overview

This project was developed step by step, starting with fundamental OpenCV techniques and gradually introducing more advanced computer vision, geometry, linear algebra, and state-estimation concepts.

The development process included:

* Image and video processing
* HSV-based object detection
* Morphological image processing
* Contour detection
* Object tracking
* Motion and velocity estimation
* Camera geometry and perspective projection
* Distance estimation using the pinhole camera model
* Trajectory visualization
* Exponential smoothing
* Kalman filtering
* Camera stabilization
* Top-down mapping
* YOLO-based object detection and tracking

The focus was not only on using computer vision libraries, but also on understanding the **mathematical concepts behind the implemented methods**.

---

## Development Pipeline

The project evolved from simple image processing into a complete detection and tracking pipeline:

```text
RGB Camera / Video
        │
        ▼
Image Preprocessing
        │
        ▼
HSV / YOLO Detection
        │
        ▼
Ball Detection
        │
        ▼
Object Tracking
        │
        ▼
Position & Motion Estimation
        │
        ├──► Velocity
        ├──► Trajectory
        └──► Distance / Depth
        │
        ▼
Filtering
        │
        └──► Kalman Filter
        │
        ▼
Prediction
```

---

# 1. Image Processing

The first stage focused on understanding the fundamental image-processing operations required for computer vision.

### Techniques explored

* Reading images and videos
* Webcam capture
* Resizing
* Cropping
* Image rotation
* Grayscale conversion
* Gaussian blur
* HSV color space
* Binary thresholding
* Canny edge detection

These operations form the foundation for the later object-detection and tracking pipeline.

### Basic Processing Pipeline

```text
Input Image
     │
     ▼
Resize / Crop
     │
     ▼
Gaussian Blur
     │
     ▼
Color Conversion
     │
     ▼
Thresholding / Edge Detection
     │
     ▼
Processed Image
```

---

# 2. HSV Ball Detection

The first football-detection approach was based on the **color of the ball**.

The image is converted from BGR to HSV, allowing the **Hue, Saturation, and Value** components to be controlled independently.

Interactive OpenCV trackbars were implemented to adjust the HSV thresholds in real time.

### Detection Pipeline

```text
Camera Frame
     │
     ▼
Gaussian Blur
     │
     ▼
BGR → HSV
     │
     ▼
HSV Threshold
     │
     ▼
Binary Mask
     │
     ▼
Morphological Operations
     │
     ▼
Contours
     │
     ▼
Ball Detection
```

### Morphological Processing

Two morphological operations are used to improve the binary mask:

**Opening**

Removes small isolated regions and noise.

```text
Erosion → Dilation
```

**Closing**

Fills small gaps and holes inside detected regions.

```text
Dilation → Erosion
```

After the mask is cleaned, contours are extracted using OpenCV.

The largest valid contour is selected and used to estimate the ball's position.

---

# 3. Object Tracking

Once the ball is detected, its position can be tracked from frame to frame.

The tracking system maintains information such as:

* Current position
* Previous position
* Movement direction
* Distance travelled
* Movement trail
* Frame rate
* Estimated velocity

### Tracking Concept

```text
Frame N
   │
   ▼
Ball Position
   │
   ▼
Frame N + 1
   │
   ▼
New Ball Position
   │
   ▼
Compare Positions
   │
   ├──► Direction
   ├──► Distance
   └──► Velocity
```

A trajectory trail is displayed to visualize the movement of the ball over time.

The movement is initially measured in **image/pixel coordinates**.

---

# 4. Camera Geometry & Distance Estimation

The project then moves from simple 2D tracking toward understanding the relationship between the camera and the real-world position of the ball.

The **pinhole camera model** is used to estimate the distance between the camera and the football.

The relationship is based on similar triangles:

```text
        Real object size
Z  ∝  ───────────────────
        Image object size
```

Using the pinhole camera model:

```text
Z = (f × H) / h
```

Where:

| Symbol | Meaning                                 |
| ------ | --------------------------------------- |
| `Z`    | Estimated distance from the camera      |
| `f`    | Camera focal length                     |
| `H`    | Real-world diameter of the ball         |
| `h`    | Detected diameter of the ball in pixels |

### Concepts Introduced

* Focal length
* Perspective projection
* Similar triangles
* Image coordinates
* Camera coordinates
* Depth estimation
* Pinhole camera model

This allows the detected size of the ball in the image to be related to its approximate distance from the camera.

---

# 5. Motion Analysis

The movement of the ball is analyzed using its detected position over time.

For two consecutive positions:

```text
(x₁, y₁) → (x₂, y₂)
```

the displacement is calculated as:

```text
Δx = x₂ - x₁
Δy = y₂ - y₁
```

The total pixel displacement is:

```text
d = √(Δx² + Δy²)
```

Velocity can then be estimated using the elapsed time:

```text
v = d / Δt
```

Where:

* `d` = displacement
* `Δt` = time between measurements
* `v` = estimated velocity

The horizontal and vertical displacement can also be used to determine the approximate direction of movement.

> **Note:** At this stage, velocity is primarily expressed in image/pixel coordinates. Converting it into real-world velocity requires reliable camera calibration and depth estimation.

---

# 6. Smoothing

Raw measurements from a camera can be noisy because of:

* Detection inaccuracies
* Lighting changes
* Camera noise
* Small changes in the detected contour
* Frame-to-frame variation

To make the measurements more stable, **exponential smoothing** is applied.

A smoothed value can be represented as:

```text
Sₜ = αXₜ + (1 - α)Sₜ₋₁
```

Where:

* `Xₜ` = current measurement
* `Sₜ₋₁` = previous smoothed value
* `Sₜ` = new smoothed value
* `α` = smoothing factor

A higher `α` reacts faster to new measurements, while a lower `α` produces stronger smoothing.

---

# 7. Kalman Filter

A **Kalman filter** was introduced to improve tracking and prediction.

Instead of relying only on the current detected position, the filter maintains an internal estimate of the system's state.

A simplified state vector can contain:

```text
x = [x, y, vx, vy]ᵀ
```

Where:

* `x, y` = ball position
* `vx, vy` = ball velocity

### Kalman Filter Cycle

```text
        ┌─────────────┐
        │  Prediction │
        └──────┬──────┘
               │
               ▼
        ┌─────────────┐
        │ Measurement │
        └──────┬──────┘
               │
               ▼
        ┌─────────────┐
        │  Correction │
        └──────┬──────┘
               │
               ▼
          New State
               │
               └──────────────► Prediction
```

The prediction step estimates where the ball should be based on its previous state.

The correction step uses the newly detected position to update that estimate.

This allows the system to maintain a more stable estimate when measurements are noisy or temporarily unavailable.

---

# 8. Top-Down Mapping & Stabilization

Perspective makes movement in the camera image difficult to interpret directly.

Additional experiments were performed with **camera stabilization** and **top-down representations**.

The objective is to transform the observed scene into a representation where movement can be analyzed more easily.

### Concepts explored

* Perspective transformation
* Homogeneous coordinates
* Coordinate transformations
* Camera motion
* Top-down mapping
* Image-to-world relationships

The top-down representation provides a more intuitive way of analyzing movement across the observed area.

---

# 9. YOLO Object Detection

The final stage moves from manually defined HSV color thresholds toward **machine-learning-based object detection**.

YOLO is used to detect the football directly from the image.

Unlike HSV segmentation, which relies on predefined color ranges, YOLO learns visual features from training data.

This makes the approach more suitable for different:

* Lighting conditions
* Backgrounds
* Camera views
* Ball appearances

### HSV vs YOLO

| HSV Detection                         | YOLO Detection                    |
| ------------------------------------- | --------------------------------- |
| Color-based                           | Learned visual features           |
| No training required                  | Requires training data/model      |
| Simple and fast                       | More robust to appearance changes |
| Sensitive to lighting                 | Better adaptability               |
| Works well in controlled environments | More suitable for complex scenes  |

The YOLO-based tracker represents the next step toward a more robust real-time football tracking system.

---

# 10. Overall System

The different stages can be combined into a larger computer-vision pipeline:

```text
                RGB Camera
                    │
                    ▼
             Image Preprocessing
                    │
                    ▼
           ┌───────────────────┐
           │   Ball Detection  │
           │                   │
           │   HSV     YOLO    │
           └─────────┬─────────┘
                     │
                     ▼
                 Tracking
                     │
                     ▼
            Position Estimation
                     │
          ┌──────────┼──────────┐
          ▼          ▼          ▼
      Velocity    Distance   Trajectory
          │          │          │
          └──────────┼──────────┘
                     ▼
                  Filtering
                     │
                     ▼
              Kalman Prediction
                     │
                     ▼
             Future Movement
```

---

# Technologies

### Programming

* Python
* NumPy
* OpenCV

### Computer Vision

* Image preprocessing
* HSV segmentation
* Thresholding
* Morphological operations
* Contour detection
* Edge detection
* Object tracking
* Motion estimation
* Perspective projection
* Camera geometry

### Filtering & Prediction

* Exponential smoothing
* Kalman filtering

### Object Detection

* YOLO

---



# Limitations

The current system still has several limitations.

HSV detection depends strongly on lighting conditions and the selected color thresholds. Pixel-based velocity is affected by perspective, camera movement, and frame rate.

Distance estimation depends on camera calibration and assumptions about the real-world size of the ball.

The Kalman filter improves the tracking estimate, but accurate football trajectory prediction requires a more complete physical model and reliable observations.

The YOLO approach also depends on the quality and variety of the training data.

---
