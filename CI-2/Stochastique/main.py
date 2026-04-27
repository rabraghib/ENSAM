import cv2
import mediapipe as mp

# 1. Initialize MediaPipe Hands and Drawing Utilities
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    static_image_mode=False,  # Video mode
    max_num_hands=2,          # Detect up to 2 hands
    min_detection_confidence=0.7,
    min_tracking_confidence=0.5
)

# 2. Access the Webcam
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("Ignoring empty camera frame.")
        continue

    # 3. Pre-process the image
    # Flip the image horizontally (selfie view) and convert BGR to RGB
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # 4. Process the frame for landmarks
    results = hands.process(rgb_frame)

    # 5. Draw the landmarks on the original frame
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS,
                mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2), # Landmark color
                mp_drawing.DrawingSpec(color=(0, 0, 255), thickness=2)                 # Connection color
            )

    # 6. Display the result
    cv2.imshow('MediaPipe Hand Tracking', frame)

    # Exit with the 'ESC' key
    if cv2.waitKey(5) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()