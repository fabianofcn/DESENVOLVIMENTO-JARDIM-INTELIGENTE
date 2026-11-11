#include <Arduino.h>
#include <DHTesp.h>
#include <LiquidCrystal_I2C.h>
#include <Wire.h>
#include <math.h>

namespace {
constexpr int DHT_PIN = 4;
constexpr int SOIL_PIN = 34;
constexpr int RELAY_PIN = 26;
constexpr int ALARM_LED_PIN = 27;
constexpr int BUZZER_PIN = 25;
constexpr int SOIL_DRY = 30;
constexpr int SOIL_WET = 45;
constexpr int SOIL_CRITICAL = 20;
constexpr float TEMP_LOW = 5.0;
constexpr float TEMP_HIGH = 35.0;
constexpr float HUMIDITY_LOW = 20.0;
constexpr float HUMIDITY_HIGH = 90.0;
constexpr unsigned long SAMPLE_INTERVAL_MS = 2500;

DHTesp dht;
LiquidCrystal_I2C lcd(0x27, 16, 2);
bool irrigating = false;

void printLine(int row, const char *text) {
  lcd.setCursor(0, row);
  int column = 0;
  while (*text && column < 16) {
    lcd.print(*text++);
    ++column;
  }
  while (column++ < 16) {
    lcd.print(' ');
  }
}

void sample() {
  const TempAndHumidity air = dht.getTempAndHumidity();
  const bool airValid = isfinite(air.temperature) && isfinite(air.humidity)
      && air.temperature >= -40 && air.temperature <= 80
      && air.humidity >= 0 && air.humidity <= 100;
  const int soil = map(analogRead(SOIL_PIN), 0, 4095, 0, 100);

  if (!airValid || soil >= SOIL_WET) {
    irrigating = false;
  } else if (soil < SOIL_DRY) {
    irrigating = true;
  }

  const bool alarm = !airValid || soil <= SOIL_CRITICAL
      || (airValid && (air.temperature <= TEMP_LOW || air.temperature >= TEMP_HIGH
                       || air.humidity <= HUMIDITY_LOW || air.humidity >= HUMIDITY_HIGH));

  digitalWrite(RELAY_PIN, irrigating ? LOW : HIGH);
  digitalWrite(ALARM_LED_PIN, alarm ? HIGH : LOW);
  if (alarm) {
    tone(BUZZER_PIN, 1000);
  } else {
    noTone(BUZZER_PIN);
  }

  char line[32];
  if (airValid) {
    snprintf(line, sizeof(line), "T:%3dC U:%3d%%", (int)roundf(air.temperature),
             (int)roundf(air.humidity));
  } else {
    snprintf(line, sizeof(line), "Erro DHT22");
  }
  printLine(0, line);
  snprintf(line, sizeof(line), "S:%3d%% B:%s %s", soil,
           irrigating ? "ON" : "OFF", alarm ? "!" : "OK");
  printLine(1, line);

  Serial.print("temperatura_C=");
  if (airValid) Serial.print(air.temperature, 1); else Serial.print("erro");
  Serial.print(" umidade_ar_pct=");
  if (airValid) Serial.print(air.humidity, 1); else Serial.print("erro");
  Serial.print(" umidade_solo_pct=");
  Serial.print(soil);
  Serial.print(" irrigacao=");
  Serial.print(irrigating ? "ligada" : "desligada");
  Serial.print(" alarme=");
  Serial.println(alarm ? "ativo" : "normal");
}
}

void setup() {
  digitalWrite(RELAY_PIN, HIGH);
  pinMode(RELAY_PIN, OUTPUT);
  pinMode(ALARM_LED_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  Serial.begin(115200);
  analogReadResolution(12);
  dht.setup(DHT_PIN, DHTesp::DHT22);
  Wire.begin(21, 22);
  lcd.init();
  lcd.backlight();
  sample();
}

void loop() {
  static unsigned long lastSample = millis();
  const unsigned long now = millis();
  if (now - lastSample >= SAMPLE_INTERVAL_MS) {
    lastSample = now;
    sample();
  }
}
