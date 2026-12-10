import RPi.GPIO as GPIO
import time
import requests

GPIO.setmode(GPIO.BCM)

trigger_pin = 23
echo_pin = 24

GPIO.setup(trigger_pin, GPIO.OUT)
GPIO.setup(echo_pin, GPIO.IN)

def measure_distance():
    GPIO.output(trigger_pin, True)
    time.sleep(0.00001)
    GPIO.output(trigger_pin, False)

    start_time = time.time()
    stop_time = time.time()

    while GPIO.input(echo_pin) == 0:
        start_time = time.time()

    while GPIO.input(echo_pin) == 1:
        stop_time = time.time()

    elapsed_time = stop_time - start_time

    # Calculate distance using speed of sound (34300 cm/s)
    # Divide by 2 for the round trip
    distance = (elapsed_time * 34300) / 2

    occupied = distance <= 20
    return occupied

zone = "A"
lastDistance = 0

Api = "https://sem3-backend-ghgzb0d0cec4hwfx.norwayeast-01.azurewebsites.net/api/ParkingSpot/signal"

def Send(signal, text):
    data = {
        "Zone": text,
        "IsOccupied": signal
    }

    try:
        print("Sending to API:", data)

        response = requests.post(Api, json=data, timeout=5)

        print("HTTP Status:", response.status_code)
        print("API Response:", response.text)

        return response.status_code == 200

    except requests.RequestException as e:
        print("Request failed:", e)
        return False

def Change(signal):
    global lastDistance

    if lastDistance == signal:
        return

    lastDistance = signal
    Send(signal, zone)

try:
    while True:
        Change(measure_distance())
        time.sleep(1)

except KeyboardInterrupt:
    print("Measurement stopped by user")

finally:
    GPIO.cleanup()
