import cv2
import time

# open webcam
cap = cv2.VideoCapture(0)

# background subtractor
fgbg = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50)

# allow camera to stabilize
time.sleep(5)

while True:
  ret, frame = cap.read()
  if not ret:
    continue

  # resize for faster processing
  frame = cv2.resize(frame, (640, 480))

  # convert to grayscale
  gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

  # apply background subtraction
  mask = fgbg.apply(gray)

  # remove shadows
  _, mask = cv2.threshold(mask, 250, 255, cv2.THRESH_BINARY)

  # reduce noise
  mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, None, iterations=2)

  # detect moving contours
  contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

  motion_detected = False

  for c in contours:
    if cv2.contourArea(c) > 4000:   # ignore small movement
      motion_detected = True
      break

  if motion_detected:
    print("Motion detected")
  else:
    print("No motion")

  # reduce CPU usage
  time.sleep(0.5)