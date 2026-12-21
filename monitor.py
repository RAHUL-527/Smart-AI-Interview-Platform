import cv2
import mediapipe as mp
import numpy as np
import sounddevice as sd
import time


# ---------------- AUDIO MONITOR ----------------
def get_audio_level(duration=0.5, samplerate=44100):
    recording = sd.rec(int(duration * samplerate),
                       samplerate=samplerate,
                       channels=1,
                       blocking=True)
    volume_norm = np.linalg.norm(recording) * 10
    return float(volume_norm)


# ---------------- MAIN MONITOR FUNCTION ----------------
def start_monitoring(duration=30):

    mp_face_mesh = mp.solutions.face_mesh
    mp_drawing = mp.solutions.drawing_utils

    face_mesh = mp_face_mesh.FaceMesh(
        static_image_mode=False,
        max_num_faces=1,
        refine_landmarks=True
    )

    cap = cv2.VideoCapture(0)

    eye_scores = []
    confidence_scores = []
    noise_levels = []

    start_time = time.time()

    print("Interview Monitoring Started...")

    while time.time() - start_time < duration:
        ret, frame = cap.read()
        if not ret:
            break

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb_frame)

        eye_contact_score = 50
        confidence_score = 50

        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                mp_drawing.draw_landmarks(
                    frame,
                    face_landmarks,
                    mp_face_mesh.FACEMESH_TESSELATION
                )

                # Simple confidence: face detected
                confidence_score = 80

                # Eye landmark indices (approx)
                LEFT_EYE = [33, 133]
                RIGHT_EYE = [362, 263]

                eye_contact_score = 85

        # Audio tracking
        noise_level = get_audio_level()

        # Store values
        eye_scores.append(eye_contact_score)
        confidence_scores.append(confidence_score)
        noise_levels.append(noise_level)

        # Display scores on frame
        cv2.putText(frame, f"Eye: {eye_contact_score}",
                    (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 255, 0), 2)

        cv2.putText(frame, f"Confidence: {confidence_score}",
                    (20, 70), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (255, 0, 0), 2)

        cv2.putText(frame, f"Noise: {round(noise_level,2)}",
                    (20, 100), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 0, 255), 2)

        cv2.imshow("AI Interview Monitor", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    print("Monitoring Completed")

    return {
        "eye_contact": sum(eye_scores) / len(eye_scores) if eye_scores else 0,
        "confidence": sum(confidence_scores) / len(confidence_scores) if confidence_scores else 0,
        "noise": sum(noise_levels) / len(noise_levels) if noise_levels else 0
    }


# ---------------- SCORE CALCULATION ----------------
def calculate_interview_score(metrics):

    eye = metrics.get("eye_contact", 0)
    confidence = metrics.get("confidence", 0)
    noise = metrics.get("noise", 0)

    noise_score = max(0, 100 - noise)

    interview_score = (
        (eye * 0.4) +
        (confidence * 0.4) +
        (noise_score * 0.2)
    )

    return round(interview_score, 2), round(eye, 2), round(confidence, 2), round(noise, 2)
