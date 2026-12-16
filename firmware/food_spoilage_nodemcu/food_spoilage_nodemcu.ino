/*
  Smart Food Spoilage Detection - NodeMCU ESP8266 firmware
  Sends one CSV line per 2 s:  temperature_C,humidity_%,mq135_raw,mq3_alarm
  Accepts "B1" / "B0" from the PC dashboard to switch the buzzer on / off.

  NOTE: the ESP8266 has only ONE analog pin (A0). MQ-135 uses A0; the MQ-3
  module is read through its digital output (DO, threshold set with the
  module's potentiometer). Change the pins below to match your wiring.
  Library: "DHT sensor library" by Adafruit (+ Adafruit Unified Sensor).
*/
#include <DHT.h>

#define DHT_PIN    D4
#define DHT_TYPE   DHT11
#define MQ3_DO_PIN D5
#define BUZZER_PIN D6
#define MQ135_PIN  A0

DHT dht(DHT_PIN, DHT_TYPE);

void setup() {
  Serial.begin(115200);
  pinMode(MQ3_DO_PIN, INPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  digitalWrite(BUZZER_PIN, LOW);
  dht.begin();
}

void loop() {
  float t = dht.readTemperature();
  float h = dht.readHumidity();
  int mq135 = analogRead(MQ135_PIN);
  int mq3Alarm = (digitalRead(MQ3_DO_PIN) == LOW) ? 1 : 0;  // most modules pull DO low on detection

  if (isnan(t) || isnan(h)) {
    Serial.println("ERR,dht");
  } else {
    Serial.printf("%.1f,%.1f,%d,%d\n", t, h, mq135, mq3Alarm);
  }

  // Wait 2 s (DHT11 needs >= 1 s) while listening for buzzer commands.
  unsigned long start = millis();
  while (millis() - start < 2000) {
    if (Serial.available()) {
      String cmd = Serial.readStringUntil('\n');
      cmd.trim();
      if (cmd == "B1") digitalWrite(BUZZER_PIN, HIGH);
      else if (cmd == "B0") digitalWrite(BUZZER_PIN, LOW);
    }
    delay(10);
  }
}
