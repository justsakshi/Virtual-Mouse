import cv2

# Try using the DirectShow backend (more stable on Windows)
cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cam.isOpened():
    print("❌ Camera not detected.")
else:
    print("✅ Camera opened successfully (CAP_DSHOW).")
    while True:
        ret, frame = cam.read()
        if not ret:
            print("Frame not received!")
            break
        cv2.imshow("Camera Test", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cam.release()
cv2.destroyAllWindows()
