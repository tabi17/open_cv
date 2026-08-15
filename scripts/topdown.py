import numpy as np


def camera_to_ground(x_cam, y_cam, z_cam, camera_height_m, camera_tilt_deg):

    tilt_rad = np.radians(camera_tilt_deg)

    forward_ground = z_cam * np.cos(tilt_rad) - y_cam * np.sin(tilt_rad)
    height_below_camera = z_cam * np.sin(tilt_rad) + y_cam * np.cos(tilt_rad)

    ground_x = x_cam
    ground_z = forward_ground
    height_above_ground = camera_height_m - height_below_camera

    return ground_x, ground_z, height_above_ground