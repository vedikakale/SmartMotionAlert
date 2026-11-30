from gpiozero import MotionSensor
from time import sleep

pir = MotionSensor(17)

print("PIR Motion Sensor Test")
print("----------------------")
print("Allowing sensor to stabilize for 10 seconds...")

sleep(10)

print("Sensor ready!")
print("Move in front of the sensor.")
print("Press Ctrl+C to stop.")

try:
    while True:
        pir.wait_for_motion()
        print("MOTION DETECTED!")

        pir.wait_for_no_motion()
        print("No motion detected.")

except KeyboardInterrupt:
    print("\nTest stopped.")

finally:
    pir.close()
