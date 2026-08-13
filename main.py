import cv2
import numpy as np
import time

# -----------------------------
# Invisibility Cloak Project
# -----------------------------

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Camera open nahi ho raha!")
    exit()

print("📷 Camera starting...")
print("⏳ Background capture ke liye 5 seconds wait karo.")
print("🧙‍♂️ Uske baad colored cloth camera ke saamne lao.")

# Give camera time to adjust exposure
time.sleep(2)

# Capture background
for i in range(30):
    ret, background = cap.read()

    if not ret:
        print("❌ Background capture failed!")
        cap.release()
        exit()

# Flip background
background = cv2.flip(background, 1)

print("✅ Background captured!")

while True:

    ret, frame = cap.read()

    if not ret:
        print("❌ Camera frame nahi mil raha.")
        break

    # Mirror effect
    frame = cv2.flip(frame, 1)

    # Convert BGR → HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # --------------------------------
    # RED COLOR RANGE
    # --------------------------------

    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])

    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    mask = mask1 + mask2

    # --------------------------------
    # REMOVE NOISE
    # --------------------------------

    kernel = np.ones((5, 5), np.uint8)

    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_OPEN,
        kernel
    )

    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_DILATE,
        kernel
    )

    # --------------------------------
    # CREATE INVERSE MASK
    # --------------------------------

    mask_inv = cv2.bitwise_not(mask)

    # Keep normal person/background
    normal_part = cv2.bitwise_and(
        frame,
        frame,
        mask=mask_inv
    )

    # Replace red area with background
    invisible_part = cv2.bitwise_and(
        background,
        background,
        mask=mask
    )

    # Combine both
    result = cv2.add(
        normal_part,
        invisible_part
    )

    # --------------------------------
    # DISPLAY
    # --------------------------------

    cv2.putText(
        result,
        "INVISIBILITY CLOAK",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    cv2.imshow(
        "Harry Potter - Invisibility Cloak",
        result
    )

    # Press Q to quit
    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()