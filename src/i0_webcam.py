# This script captures video from the default webcam, converts each frame to the HSV color space,
# and displays the resulting video stream in a window.

import cv2

# --- 1. Initialize the webcam ---
# cv2.VideoCapture(0) initializes the default webcam.
# If you have multiple webcams, you can try different integer values (e.g., 1, 2).
webcam = cv2.VideoCapture(0)

# --- 2. Process and display the webcam feed ---
# The while loop reads the webcam feed frame by frame.
while True:
    # webcam.read() returns a boolean (ret) indicating if a frame was captured successfully,
    # and the captured frame itself.
    ret, frame = webcam.read()

    # Convert the captured frame from BGR to HSV color space.
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Check if a frame was captured successfully.
    if ret:
        # Display the current frame in a window named 'frame_webcam'.
        cv2.imshow('frame_webcam', frame)

        # Wait for a key press for 1 millisecond.
        # If the pressed key is 'q', break the loop.
        if cv2.waitKey(1) & 0xFF == ord('q'):  # press Q to quit
            break

# --- 3. Clean up ---
# Release the webcam resource.
webcam.release()
# Close all OpenCV windows.
cv2.destroyAllWindows()