def estimate_z(pixel_diameter, focal_length_px, real_diameter_m):

    if pixel_diameter <= 0:
        return None

    z = (real_diameter_m * focal_length_px) / pixel_diameter
    return z


def estimate_xy(cx_pixel, cy_pixel, z, fx, fy, cx, cy):

    x = (cx_pixel - cx) * z / fx
    y = (cy_pixel - cy) * z / fy

    return x, y


def estimate_position(cx_pixel, cy_pixel, pixel_diameter, fx, fy, cx, cy, real_diameter_m):

    z = estimate_z(pixel_diameter, fx, real_diameter_m)

    if z is None:
        return None

    x, y = estimate_xy(cx_pixel, cy_pixel, z, fx, fy, cx, cy)

    return x, y, z