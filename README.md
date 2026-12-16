# Smart Food Spoilage Detection System (IoT)

An IoT prototype that monitors gas levels, temperature and humidity around stored food and raises an alert when readings cross set thresholds.

## Features
- Real-time gas, temperature and humidity monitoring
- Python dashboard
- Threshold-based alerts with buzzer and dashboard notification
- Low-cost hardware

## Architecture
`Sensors → NodeMCU ESP8266 → Serial → Python dashboard → Threshold check → Alert`

## Hardware
- NodeMCU ESP8266
- MQ-3 gas sensor
- MQ-135 gas sensor
- DHT-11 temperature and humidity sensor
- Buzzer
- Breadboard, jumper wires, power supply

## Software
- Arduino IDE (Embedded C/C++)
- Python

## Future Enhancements
- Machine learning for food-specific classification
- Cloud storage and remote monitoring
- Mobile notifications
- Food-specific gas sensors and better calibration
- Historical data analysis

> **Note:** This prototype shows possible spoilage indicators only. It does not certify that food is safe to eat.

## Repository Layout
```
firmware/food_spoilage_nodemcu/   NodeMCU sketch (Arduino IDE)
dashboard/                        Python dashboard + requirements.txt
```

## Wiring (edit pins in the sketch if yours differ)
| Component | NodeMCU pin |
|---|---|
| DHT-11 data | D4 |
| MQ-135 analog out | A0 |
| MQ-3 digital out (DO) | D5 |
| Buzzer | D6 |

The ESP8266 has a single analog input, so MQ-3 is read through its digital output.

## How to Run
1. Arduino IDE: install the ESP8266 board package and the *DHT sensor library* (Adafruit). Open the sketch, select **NodeMCU 1.0**, upload.
2. `cd dashboard && pip install -r requirements.txt`
3. `python dashboard.py --port COM3` (Linux/macOS: `/dev/ttyUSB0`). Try `python dashboard.py --demo` with no hardware.

Thresholds are at the top of `dashboard.py`; calibrate them for your sensors and food.
