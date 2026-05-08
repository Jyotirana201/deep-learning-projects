# import cv2
# img = cv2.imread("DL/facedetection/my_image.jpg")
# face_detector = cv2.CascadeClassifier("DL/facedetection/haarcascade_frontalface_default.xml")
# faces = face_detector.detectMultiScale(img, scaleFactor=1.4, minNeighbors=3, minSize=(10, 10))
# for (x, y, w, h) in faces:
#     img[y:y+h, x:x+w] = cv2.GaussianBlur(img[y:y+h, x:x+w], (51, 51), 30)
# cv2.imshow("Blurred Faces", img)
# cv2.waitKey(0)


import cv2
capture = cv2.VideoCapture(0)
# face_detector = cv2.CascadeClassifier("DL/facedetection/haarcascade_frontalface_default.xml")
while True:
    ret, frame = capture.read()   
    face_detector = cv2.CascadeClassifier("DL/facedetection/haarcascade_frontalface_default.xml") 
    faces = face_detector.detectMultiScale(frame, scaleFactor=1.4, minNeighbors=3, minSize=(10,10))
    for (x, y, w, h) in faces:
        frame[y:y+h, x:x+w] = cv2.GaussianBlur(frame[y:y+h, x:x+w], (51, 51), 30)
    cv2.imshow("Face Blur", frame)
    if cv2.waitKey(20) & 0xFF == ord("x"):
        break
