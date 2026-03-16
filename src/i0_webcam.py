import cv2

# read
webcam = cv2.VideoCapture(0)

# visualize
while True:
    ret, frame = webcam.read()
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    if ret:
        cv2.imshow('frame_webcam', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):  # press Q to quit
            break

# clean up
webcam.release()
cv2.destroyAllWindows()