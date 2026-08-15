# scripts/camera_config.py

# --- Camera intrinsics (Intel RealSense D435i RGB sensor assumption) ---
# These values are only valid if the source video is exactly 1920x1080.
# If the actual footage resolution differs, fx/fy/cx/cy must be rescaled
# proportionally (fx *= actual_width / 1920, etc.) before use.
#
# fx, fy   = focal length in pixels (horizontal / vertical)
#            derived from: fx = width / (2 * tan(HFOV/2))
#                           fy = height / (2 * tan(VFOV/2))
#            assumed HFOV = 87 deg, VFOV = 58 deg
# cx, cy   = principal point, assumed at image center (no better data available)
# distortion = assumed zero (no lens calibration data available, treated as ideal pinhole)
#
# --- Physical scene assumptions ---
# BALL_DIAMETER_M  = standard size-5 football, ~22cm (not given exactly in the
#                     challenge spec, assumed as the closest standard value)
# CAMERA_HEIGHT_M  = height of camera above ground
# CAMERA_TILT_DEG  = downward camera tilt from horizontal, needed later to convert
#                     camera-relative (x, y, z) into ground-plane coordinates

RESOLUTION_WIDTH = 1280
RESOLUTION_HEIGHT = 720

FX = 1058
FY = 1018
CX = 960
CY = 540

DISTORTION = 0

BALL_DIAMETER_M = 0.22

CAMERA_HEIGHT_M = 1.7
CAMERA_TILT_DEG = 15


def get_scaled_intrinsics(frame_width, frame_height):

    scale_x = frame_width / RESOLUTION_WIDTH
    scale_y = frame_height / RESOLUTION_HEIGHT

    fx = FX * scale_x
    fy = FY * scale_y
    cx = CX * scale_x
    cy = CY * scale_y

    return fx, fy, cx, cy