#include <Adafruit_LiquidCrystal.h>

int ledsPin = 3;
int IRSensorPin = 2;
bool isDetected;

Adafruit_LiquidCrystal lcd_1(0);

void setup()
{
  lcd_1.begin(16, 2);
  pinMode(ledsPin, OUTPUT);
  pinMode(IRSensorPin, INPUT);
}

void loop()
{
  lcd_1.clear();
  lcd_1.setCursor(0, 0);
  isDetected = digitalRead(IRSensorPin) == 0;
  if (isDetected) {
    lcd_1.print("Obstacle Present");
    digitalWrite(ledsPin, 1);
    delay(1000);
    digitalWrite(ledsPin, 0);
    delay(1000);
  } else {
    lcd_1.print("Pas d'obstacle");
    digitalWrite(ledsPin, 1);
    delay(2000);
  }
}