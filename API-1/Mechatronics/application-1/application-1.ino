int distance = 0;
int triggerPin=7;
int echoPin=6;

void setup()
{
  pinMode(12, OUTPUT);
  pinMode(13, OUTPUT);
  pinMode(triggerPin, OUTPUT);
  pinMode(echoPin, INPUT);
  Serial.begin(9600);
}

void loop()
{
  distance = 0.017 * readDistance();
  Serial.println(distance);
  digitalWrite(12, 0);
  digitalWrite(13, 0);
  if(distance > 7 && distance < 20) {
    digitalWrite(12, 1);
  } else {
    digitalWrite(13, 1);
  }
  delay(200);
}

long readDistance()
{
  digitalWrite(triggerPin, LOW);
  delayMicroseconds(5);
  digitalWrite(triggerPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(triggerPin, LOW);
  return pulseIn(echoPin, HIGH);
}
