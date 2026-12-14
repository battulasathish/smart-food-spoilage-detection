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
