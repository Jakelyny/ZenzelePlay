import numpy as np
import cv2
from scipy.spatial import distance as dist
import time
import logging
def calibrate_blinks(face_mesh, cap, left_eye_indices, right_eye_indices, num_blinks=10):

    logging.info(f"Por favor, pisque {num_blinks} vezes para calibrar o sistema.")

    blink_counter = 0
    ear_values = []
    eye_closed = False  # Estado atual do olho
    blink_start_time = None  # Tempo de fechamento do olho

    EYE_AR_THRESH = 0.20
    MIN_BLINK_DURATION = 0.1  # Mínimo de uma piscada

    while blink_counter < num_blinks:
        success, image = cap.read()
        if not success:
            continue

        # Espelha a imagem
        image = cv2.flip(image, 1)

        results = face_mesh.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))

        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                landmarks = face_landmarks.landmark

                # Landmarks do índice dos olhos
                left_eye = [(landmarks[i].x, landmarks[i].y) for i in left_eye_indices]
                right_eye = [(landmarks[i].x, landmarks[i].y) for i in right_eye_indices]

                if len(left_eye) == 6 and len(right_eye) == 6:
                    # Calcula EAR
                    left_ear = eye_aspect_ratio(left_eye)
                    right_ear = eye_aspect_ratio(right_eye)
                    ear = (left_ear + right_ear) / 2.0

                    if ear < EYE_AR_THRESH:  # Olhos fechados
                        if not eye_closed:
                            eye_closed = True
                            blink_start_time = time.time()  # Marca o tempo de início da piscada

                    else:  # Olhos abertos
                        if eye_closed:
                            eye_closed = False
                            blink_duration = time.time() - blink_start_time

                            # Verifica se a piscada durou o suficiente para ser considerada válida
                            if blink_duration > MIN_BLINK_DURATION:
                                blink_counter += 1
                                ear_values.append(ear)
                                logging.info(f"Piscada {blink_counter}/{num_blinks} detectada")

                    cv2.putText(image, f"Piscadas: {blink_counter}/{num_blinks}", (10, 30),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                else:
                    logging.info("Erro: Não foi possível encontrar os 6 pontos dos olhos. Reajuste a captura.")

        cv2.imshow("Calibrando Piscadas", image)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    if len(ear_values) > 0:
        ear_mean = np.mean(ear_values)
        ear_std = np.std(ear_values)
        logging.info(f"Calibração concluída. EAR Média: {ear_mean}, EAR Desvio Padrão: {ear_std}")
        return ear_mean, ear_std
    else:
        logging.info("Erro: Nenhuma piscada foi registrada durante a calibração.")
        return None, None


def eye_aspect_ratio(eye):

    A = dist.euclidean(eye[1], eye[5])
    B = dist.euclidean(eye[2], eye[4])
    C = dist.euclidean(eye[0], eye[3])
    ear = (A + B) / (2.0 * C)
    return ear
