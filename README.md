OpenCV Football Tracking \& Computer Vision



A hands-on computer vision project built with Python and OpenCV, developed as a progression from basic image processing to real-time football detection, tracking, motion analysis, camera geometry, filtering, and object detection with YOLO.



The main goal of the project is to detect a football from an RGB camera and estimate its position, movement and trajectory relative to the camera, with the longer-term goal of predicting its next movement.



Project Overview



This project was developed step by step, starting with fundamental OpenCV techniques and gradually introducing more advanced computer vision and mathematical concepts.



The development process included:



Image and video processing

HSV-based object detection

Morphological image processing

Contour detection

Object tracking

Motion and velocity estimation

Camera geometry and perspective projection

Distance estimation using the pinhole camera model

Trajectory visualization

Exponential smoothing

Kalman filtering

Camera stabilization and top-down mapping

YOLO-based object detection and tracking



The project focuses on understanding not only how to use computer vision libraries, but also the mathematics and reasoning behind the implemented methods.



Development Pipeline



The project evolved through the following pipeline:



RGB Camera / Video

&#x20;       │

&#x20;       ▼

Image Preprocessing

&#x20;       │

&#x20;       ▼

HSV / YOLO Detection

&#x20;       │

&#x20;       ▼

Ball Detection

&#x20;       │

&#x20;       ▼

Object Tracking

&#x20;       │

&#x20;       ▼

Position \& Motion Estimation

&#x20;       │

&#x20;       ├──► Velocity

&#x20;       ├──► Trajectory

&#x20;       └──► Distance / Depth

&#x20;       │

&#x20;       ▼

Filtering

&#x20;       │

&#x20;       └──► Kalman Filter

&#x20;       │

&#x20;       ▼

Prediction

1\. Image Processing



The first stage focused on understanding the basic tools required for computer vision.



Techniques explored include:



Reading images and videos

Webcam capture

Resizing and cropping

Image rotation

Grayscale conversion

Gaussian blur

HSV color space

Binary thresholding

Canny edge detection



These operations provide the foundation for the later detection and tracking pipeline.



2\. HSV Ball Detection



The first football detection approach uses the ball's color.



The image is converted from RGB/BGR into HSV, where the Hue, Saturation and Value components can be controlled independently.



Interactive trackbars were implemented to adjust the HSV thresholds in real time.



Camera Frame

&#x20;    ↓

Gaussian Blur

&#x20;    ↓

BGR → HSV

&#x20;    ↓

HSV Threshold

&#x20;    ↓

Binary Mask

&#x20;    ↓

Morphological Operations

&#x20;    ↓

Contours

&#x20;    ↓

Ball Detection



Morphological opening and closing are used to remove small noise and fill gaps in the detected region.



The largest valid contour is then selected and used to estimate the ball's position.



3\. Object Tracking



Once the ball is detected, its position is tracked from frame to frame.



The tracking system keeps information about:



Current position

Previous position

Movement direction

Distance travelled

Movement trail

Frame rate



A trajectory trail is displayed to visualize the ball's movement.



The system also estimates velocity from the change in pixel position over time.



4\. Camera Geometry \& Distance Estimation



The project then moves from simple pixel tracking toward understanding the 3D relationship between the camera and the ball.



The pinhole camera model is used to estimate the distance between the camera and the ball.



The approach is based on the relationship:



&#x20;       Real object size

Distance ────────────────

&#x20;       Image object size



Using similar triangles:



Z = (f × H) / h



where:



Z = estimated distance from the camera

f = camera focal length

H = real-world ball diameter

h = detected ball diameter in pixels



This introduces the concepts of:



Focal length

Perspective projection

Similar triangles

Image coordinates

Camera coordinates

Depth estimation

5\. Motion Analysis



The movement of the ball is analyzed using its detected position over time.



The system calculates:



Δx = x₂ - x₁

Δy = y₂ - y₁



and the pixel displacement:



distance = √(Δx² + Δy²)



Velocity is then estimated using the elapsed time between frames:



velocity = distance / Δt



The system also determines the approximate movement direction from the horizontal and vertical displacement.



6\. Smoothing



Raw measurements from a camera are noisy.



To make the estimated movement more stable, exponential smoothing is applied to measurements such as position and velocity.



This reduces small frame-to-frame fluctuations while still allowing the system to respond to real movement.



7\. Kalman Filter



A Kalman filter was introduced to improve tracking and prediction.



Instead of relying only on the current detected position, the filter maintains an internal estimate of the system's state.



A simplified state can contain:



\[x, y, vx, vy]



where:



x, y = ball position

vx, vy = ball velocity



The Kalman filter alternates between two main steps:



Prediction

&#x20;    ↓

Measurement

&#x20;    ↓

Correction

&#x20;    ↓

Prediction

&#x20;    ↓

...



This allows the system to continue estimating the ball's position even when measurements are noisy or temporarily unreliable.



8\. Top-Down Mapping \& Stabilization



Perspective makes movement in the camera image difficult to interpret directly.



Additional experiments were therefore made with camera stabilization and top-down representations.



The goal is to transform the observed scene into a representation that makes movement easier to analyze.



This introduces concepts such as:



Perspective transformation

Homogeneous coordinates

Coordinate transformations

Camera motion

Top-down mapping

9\. YOLO Object Detection



The final stage moves from manually defined HSV color thresholds toward machine-learning-based object detection.



YOLO is used to detect the football directly from the image.



Compared with HSV detection, YOLO can learn visual features instead of relying only on a predefined color range.



This provides a more general approach for detecting the ball under different:



Lighting conditions

Backgrounds

Camera views

Ball appearances



The YOLO-based tracker is intended as a step toward a more robust real-time football tracking and prediction system.

