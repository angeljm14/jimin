import time
import board
import adafruit_dht
import RPi.GPIO as GPIO


LED_PIN = 17
GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_PIN, GPIO.OUT)

dht_sensor = adafruit_dht.DHT22(board.D4, use_pulseio=False)

while True:
    try:
        humidity = dht_sensor.humidity
        temperature = dht_sensor.temperature

        if humidity is not None and temperature is not None:
            print(f"temperature: {temperature:.1f}C, humidity: {humidity:.1f}%")

            if humidity >= 70:
                GPIO.output(LED_PIN, GPIO.HIGH)
                print("high humidity!! LED ON!!")
            else:
                GPIO.output(LED_PIN, GPIO.LOW)
        
        time.sleep(2)
    except RuntimeError as e:
        print(f"error: {e}")
    except keyboardInterrupt:
        GPIO.output(LED_PIN, GPIO.LOW)
        GPIO.cleanup()
        break