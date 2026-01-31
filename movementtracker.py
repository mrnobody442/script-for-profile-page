import cv2

# Buka webcam
cap = cv2.VideoCapture(0)

# Frame pertama untuk referensi
first_frame = None

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)  # Agar tidak mirror
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (21, 21), 0)

    # Simpan frame pertama
    if first_frame is None:
        first_frame = gray
        continue

    # Hitung perbedaan antara frame sekarang dan frame pertama
    diff_frame = cv2.absdiff(first_frame, gray)
    thresh_frame = cv2.threshold(diff_frame, 30, 255, cv2.THRESH_BINARY)[1]
    thresh_frame = cv2.dilate(thresh_frame, None, iterations=2)

    # Cari kontur (area gerakan)
    contours, _ = cv2.findContours(thresh_frame.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    motion_detected = False
    for contour in contours:
        if cv2.contourArea(contour) < 10000:  # Abaikan gerakan kecil
            continue
        motion_detected = True
        (x, y, w, h) = cv2.boundingRect(contour)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 3)

    # Tambahkan teks jika ada gerakan
    if motion_detected:
        cv2.putText(frame, "MOTION DETECTED!", (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)

    # Tampilkan video
    cv2.imshow("Motion Detector", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()