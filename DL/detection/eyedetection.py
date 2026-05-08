# import cv2
# face_cascade = cv2.CascadeClassifier("DL/facedetection/haarcascade_frontalface_default.xml")
# eye_cascade = cv2.CascadeClassifier("DL/facedetection/haarcascade_eye.xml")
# img = cv2.imread("DL/facedetection/smileandsad.jpg")
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# faces = face_cascade.detectMultiScale(gray, 1.3, 5)
# for (x, y, w, h) in faces:
#     roi_gray = gray[y:y+h, x:x+w]
#     roi_color = img[y:y+h, x:x+w]
#     eyes = eye_cascade.detectMultiScale(roi_gray)
#     for (ex, ey, ew, eh) in eyes:
#         cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)

# cv2.imshow("Eye Detection", img)
# cv2.waitKey(0)



import cv2
capture = cv2.VideoCapture(0)

while True:
    ret, frame = capture.read()
    eye_detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    eyes = eye_detector.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5, minSize=(20, 20))
    for (x, y, w, h) in eyes:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
    cv2.imshow("Eye Detection", frame)
    if cv2.waitKey(20) & 0xFF == ord("x"):
        break




