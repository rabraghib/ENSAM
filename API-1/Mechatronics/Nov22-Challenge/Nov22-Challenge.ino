int rightMotorsENA = 10;
int rightMotorsPin1 = 9;
int rightMotorsPin2 = 8;

int leftMotorsENA = 6;
int leftMotorsPin1 = 5;
int leftMotorsPin2 = 4;

char command = 0;

void setup() {
  Serial.begin(9600); 
  // Motors Pins
  pinMode(rightMotorsENA, OUTPUT);
  pinMode(rightMotorsPin1, OUTPUT);
  pinMode(rightMotorsPin2, OUTPUT);
  pinMode(leftMotorsENA, OUTPUT);
  pinMode(leftMotorsPin1, OUTPUT);
  pinMode(leftMotorsPin2, OUTPUT);
}

void loop() {
  if(Serial.available() > 0) {
    command = Serial.read();
    setMovement(0, 0);
    if (command == 'F') setMovement(1, 1); // forward
    if (command == 'R') setMovement(1, -1); // right
    if (command == 'L') setMovement(-1, 1); // left
    if (command == 'B') setMovement(-1, -1); // back
  }
}

// leftMotors & rightMotors should be 0, -1 or 1
void setMovement(int leftMotors, int rightMotors) {
  digitalWrite(leftMotorsPin1, leftMotorsENA > 0);
  digitalWrite(leftMotorsPin2, leftMotorsENA < 0);
  
  digitalWrite(rightMotorsPin1, rightMotorsENA > 0);
  digitalWrite(rightMotorsPin2, rightMotorsENA < 0);

  analogWrite(leftMotorsENA, 200);
  analogWrite(rightMotorsENA, 200);
}
