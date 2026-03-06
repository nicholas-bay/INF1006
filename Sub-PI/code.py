from gpiozero import DistanceSensor
from time import sleep
TRIGGER_DISTANCE = 0.25
ultrasonic = DistanceSensor(echo=4, trigger=17)
previous_state = None
while True:
  current_state = ultrasonic.distance < TRIGGER_DISTANCE
  if current_state != previous_state:
    if current_state:
      print("In range")
    else:
      print("Out of range")
  previous_state = current_state
  sleep(0.2)