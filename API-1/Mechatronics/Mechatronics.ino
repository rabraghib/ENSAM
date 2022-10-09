int value = 0;

void setup() {
  for (int i = 6; i <= 13; i++){
    pinMode(i, OUTPUT);
  }
  digitalWrite(6, 1);
}

void loop() {
  value = analogRead(A0);
  digitalWrite(7, value > 127);
  digitalWrite(8, value > 255);
  digitalWrite(9, value > 384);
  digitalWrite(10, value > 512);
  digitalWrite(11, value > 640);
  digitalWrite(12, value > 768);
  digitalWrite(13, value == 1023);
  delay(50);
}
