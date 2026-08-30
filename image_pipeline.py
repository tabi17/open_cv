import cv2

from scripts.processing import preprocess_frame, build_color_mask, find_largest_object
from scripts import overlay

IMAGE_PATH = "images.jpg"


def nothing(x):
    pass


frame = cv2.imread(IMAGE_PATH)

if frame is None:
    raise RuntimeError("Image not found")

print("Shape of the frame:",frame.shape)


# small = cv2.resize(frame, (640, 480))

# small = cv2.resize(
#     img,
#     None,
#     fx=0.5,
#     fy=0.5
# )

# crop = frame[100:400, 200:600]#slicing
#
# rotated = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)
#
# gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#
# hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
# rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)


cv2.namedWindow("HSV Controls")

cv2.createTrackbar("H Min", "HSV Controls", 0, 179, nothing)
cv2.createTrackbar("H Max", "HSV Controls", 10, 179, nothing)

cv2.createTrackbar("S Min", "HSV Controls", 100, 255, nothing)
cv2.createTrackbar("S Max", "HSV Controls", 255, 255, nothing)

cv2.createTrackbar("V Min", "HSV Controls", 100, 255, nothing)
cv2.createTrackbar("V Max", "HSV Controls", 255, 255, nothing)

# blur = cv2.GaussianBlur(frame,
#                   (7, 7)#kernel size
#                 ,0 ) #sigma X)
# cv2.imshow("Blur", blur)
#
# _, threshold = cv2.threshold( #transforms grayscale into a binary image(black and white)
#     gray,
#     120,#threashold ... the amount of black and white changed
#     255,
#     cv2.THRESH_BINARY
# )
# cv2.imshow("Thresh", threshold)
#
#
#
# edges = cv2.Canny(gray, 50, 150)#lower threshold and upper threshold
# edges2 = cv2.Canny(gray, 100, 200)
# edges3 = cv2.Canny(gray, 150, 250)
#
# cv2.imshow("Edges", edges)
# cv2.imshow("Edges2", edges2)
# cv2.imshow("Edges3", edges3)


while True:

    display = frame.copy()

    h_min = cv2.getTrackbarPos("H Min", "HSV Controls")
    h_max = cv2.getTrackbarPos("H Max", "HSV Controls")

    s_min = cv2.getTrackbarPos("S Min", "HSV Controls")
    s_max = cv2.getTrackbarPos("S Max", "HSV Controls")

    v_min = cv2.getTrackbarPos("V Min", "HSV Controls")
    v_max = cv2.getTrackbarPos("V Max", "HSV Controls")

    lower = (h_min, s_min, v_min)
    upper = (h_max, s_max, v_max)

    hsv = preprocess_frame(frame)
    mask = build_color_mask(hsv, lower, upper)

    largest_contour, largest_area = find_largest_object(mask)#

    if largest_contour is not None:

        x, y, w, h = cv2.boundingRect(largest_contour)

        cx = x + w // 2
        cy = y + h // 2

        overlay.draw_bounding_box(display, x, y, w, h)
        overlay.draw_center(display, cx, cy)

    cv2.imshow("Image Detection", display)
    cv2.imshow("Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cv2.destroyAllWindows()
