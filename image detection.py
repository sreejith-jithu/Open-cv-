import cv2

face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

img = cv2.imread('pic1.jpg')

half = cv2.resize(img, (0,0), fx=0.2, fy=0.2)

gray = cv2.cvtColor(half, cv2.COLOR_BGR2GRAY)

faces = face_cascade.detectMultiScale(gray,1.1,4)

for (x,y,w,h) in faces:
	cv2.rectangle(half, (x,y), (x+w, y+h), (0,0,255), 2)

cv2.imshow('img',half)
cv2.waitKey()
