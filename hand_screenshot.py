import cv2
import mediapipe as mp
import pyautogui
import time

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

last_capture_time = 0  # to avoid multiple screenshots

def is_v_sign(landmarks):
    # Finger states: extended (1) or folded (0)
    finger_open = []

    # Wrist index: 0
    # Thumb tip = 4, Index tip = 8, Middle tip = 12, Ring tip = 16, Pinky tip = 20

    # Check if index finger is open
    if landmarks[8].y < landmarks[6].y:
        finger_open.append(1)
    else:
        finger_open.append(0)

    # Middle finger
    if landmarks[12].y < landmarks[10].y:
        finger_open.append(1)
    else:
        finger_open.append(0)

    # Ring finger (should be folded)
    if landmarks[16].y < landmarks[14].y:
        finger_open.append(1)
    else:
        finger_open.append(0)

    # Pinky finger (should be folded)
    if landmarks[20].y < landmarks[18].y:
        finger_open.append(1)
    else:
        finger_open.append(0)

    # V SIGN: index open + middle open + ring folded + pinky folded
    return finger_open == [1, 1, 0, 0]


cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()
    if not success:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmark in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmark, mp_hands.HAND_CONNECTIONS)

            if is_v_sign(hand_landmark.landmark):
                current_time = time.time()
                if current_time - last_capture_time > 2:  # 2 sec gap
                    screenshot = pyautogui.screenshot()
                    filename = f"screenshot_{int(time.time())}.png"
                    screenshot.save(filename)
                    print(f"Screenshot Taken: {filename}")
                    last_capture_time = current_time

                cv2.putText(frame, "V SIGN DETECTED - Screenshot Taken!", (10, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow("Hand Gesture Screenshot Taker", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
