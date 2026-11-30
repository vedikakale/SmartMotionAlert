from gpiozero import MotionSensor, LED
from time import sleep
from datetime import datetime
import csv
import os

from luma.core.interface.serial import i2c
from luma.oled.device import ssd1306
from PIL import Image, ImageDraw, ImageFont

# Hardware setup
pir = MotionSensor(17)
led = LED(26)

serial = i2c(port=1, address=0x3C)
device = ssd1306(serial)

# File setup
LOG_FILE = "motion_log.csv"

# OLED display function
def display_screen(line1="", line2="", line3="", line4=""):
    image = Image.new("1", (128, 64))
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default()

    draw.text((0, 0), line1, font=font, fill=255)
    draw.text((0, 16), line2, font=font, fill=255)
    draw.text((0, 32), line3, font=font, fill=255)
    draw.text((0, 48), line4, font=font, fill=255)

    device.display(image)

# Create CSV file if needed
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Time", "Event"])

# Log motion events
def log_motion():
    now = datetime.now()

    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            now.strftime("%Y-%m-%d"),
            now.strftime("%H:%M:%S"),
            "Motion Detected"
        ])

# Main program
print("Smart Motion Alert System")
print("-------------------------")
print("Starting sensors...")

display_screen(
    "SMART MOTION ALERT",
    "Starting system...",
    "Please wait"
)

sleep(10)

print("System ready!")
print("Waiting for movement...")

display_screen(
    "SMART MOTION ALERT",
    "SYSTEM READY",
    "Monitoring...",
    "PIR: ACTIVE"
)

previous_motion = False

try:
    while True:
        current_motion = pir.motion_detected

        if current_motion and not previous_motion:
            print("MOTION DETECTED!")

            led.on()
            log_motion()

            display_screen(
                "SMART MOTION ALERT",
                "MOTION DETECTED!",
                "LED: ON",
                datetime.now().strftime("%H:%M:%S")
            )

        elif not current_motion and previous_motion:
            print("Movement stopped.")

            led.off()

            display_screen(
                "SMART MOTION ALERT",
                "SYSTEM READY",
                "Monitoring...",
                "LED: OFF"
            )

        previous_motion = current_motion
        sleep(0.2)

except KeyboardInterrupt:
    print("\nSystem stopped.")

finally:
    led.off()
    led.close()
    pir.close()
    device.clear()
    device.cleanup()
