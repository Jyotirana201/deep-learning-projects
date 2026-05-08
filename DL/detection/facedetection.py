# face detection with image
# import cv2
# img = cv2.imread("DL/facedetection/my_image.jpg")
# face_detector = cv2.CascadeClassifier("DL/facedetection/detect_face.xml")
# faces = face_detector.detectMultiScale(img,scaleFactor=1.4,minNeighbors=3,minSize=(10,10))
# for (x,y,w,h) in faces:
#     cv2.rectangle(img,(x,y),(w+x,h+y),(4,255,80),4)
# cv2.imshow("image",img)
# cv2.waitKey(0)




# face detection webcam
import cv2
capture = cv2.VideoCapture(0)
while True:
    ret,frame = capture.read()
    face_detector = cv2.CascadeClassifier("DL/facedetection/detect_face.xml")
    faces = face_detector.detectMultiScale(frame,scaleFactor=1.4,minNeighbors=3,minSize=(10,10))
    for (x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(w+x,h+y),(4,255,21),3)
    cv2.imshow("face_detection",frame)
    if cv2.waitKey(20) & 0xFF == ord("x"):
        break