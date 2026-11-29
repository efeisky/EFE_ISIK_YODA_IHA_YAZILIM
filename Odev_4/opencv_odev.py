import cv2
import time

frameWidth = 640
frameHeight = 480

face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

cap = cv2.VideoCapture(0)
cap.set(3, frameWidth)
cap.set(4, frameHeight)

past_data = []

start_time = -1
elapsed_time = 0

def drawVariables(img, faces):

    if len(faces) > 0:
        global start_time, elapsed_time

        if start_time == -1:
            start_time = time.time()
        elapsed_time = time.time() - start_time

        for x, y, w, h in faces:
            cv2.rectangle(img, (x,y), (x+w, y+h), (0, 255, 0), 2)
            
            centerX = int(x + w/2)
            centerY = int(y + h/2)

            cv2.putText(img, f"Merkez: ({centerX}, {centerY})", (10, 30), cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 0, 255), 1)

            cv2.putText(img, f"Sayac: {elapsed_time:.2f} sn", (480, 30), cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 0, 255), 1)

            past_data.append((centerX, centerY))

            if(len(past_data) > 60):
                past_data.pop(0)
            for i in range(1, len(past_data)):
                cv2.line(img, past_data[i-1], past_data[i], (255, 0, 0), 2)
    else:
        start_time = -1
        elapsed_time = 0

    
while True:
    success, img = cap.read()
    imageGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(imageGray, 1.2, 4)

    drawVariables(img, faces)

    cv2.imshow("video", img)

    if cv2.waitKey(1) & 0XFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

