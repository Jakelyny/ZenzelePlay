import logging
import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
from PIL import Image, ImageTk
import os
import json
import threading
import pydirectinput
from calibrate_blinks import calibrate_blinks, eye_aspect_ratio
from utils import setup_mediapipe
from lines import draw_border_lines, handle_border_commands
from cursor_movement import move_cursor
import time
from voice_commands import start_voice_thread


game_path = None
calibration_data = None
cap = None
root = None
camera_label = None
face_mesh = None
mp_drawing = None
mp_drawing_styles = None
cursor_coords = None
sensitivity = 18

left_eye_holding_click = False
right_eye_holding_click = False
left_eye_was_closed = False
right_eye_was_closed = False
last_left_click_time = 0
last_right_click_time = 0
left_eye_close_duration = 0
right_eye_close_duration = 0
min_close_duration = 0.15  # Mínimo para um clique
CLICK_HOLD_TIME = 0.5  # Mínimo para manter o clique
CLICK_INTERVAL = 2.0  # Segundos entre cliques

# Índice dos olhos
left_eye_indices = [33, 160, 158, 133, 153, 144]
right_eye_indices = [362, 385, 387, 263, 373, 380]


CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480
WINDOW_WIDTH = 650
WINDOW_HEIGHT = 700


def configure_game_path():
    global game_path
    game_path = filedialog.askopenfilename(title="Selecione o jogo", filetypes=[("Executáveis", "*.exe")])
    if game_path:
        messagebox.showinfo("Caminho do Jogo", f"Caminho configurado: {game_path}")
        save_game_path()
    else:
        messagebox.showwarning("Atenção", "Nenhum caminho selecionado.")


def save_game_path():
    global game_path
    if game_path:
        try:
            with open("game_path.txt", "w") as file:
                file.write(game_path)
            logging.info(f"Caminho do jogo salvo com sucesso: {game_path}")
        except Exception as e:
            logging.info(f"Erro ao salvar o caminho do jogo: {e}")


def load_game_path():
    global game_path
    try:
        with open("game_path.txt", "r") as file:
            game_path = file.readline().strip()
            logging.info(f"Caminho do jogo carregado: {game_path}")
    except FileNotFoundError:
        game_path = None
        logging.info("Arquivo game_path.txt não encontrado.")


def start_game():
    global game_path, cap, face_mesh, calibration_data, camera_label

    load_game_path()
    logging.info(f"Verificando o caminho do jogo: {game_path}")

    if game_path and os.path.isfile(game_path):
        os.startfile(game_path)  # Inicia o jogo
        start_voice_thread()  # Inicia os comandos de voz

        # Ativa a câmera com controle de bordas
        cap = cv2.VideoCapture(0)
        face_mesh, _, _ = setup_mediapipe()

        frame_counter = 0
        lock = threading.Lock()  # Evita threads concorrentes

        def process_landmarks(frame, results):
            with lock:
                if results and results.multi_face_landmarks:
                    for face_landmarks in results.multi_face_landmarks:
                        handle_border_commands(face_landmarks.landmark, frame.shape)

        def update_frame_with_borders():
            nonlocal frame_counter
            ret, frame = cap.read()
            if not ret or frame is None:
                logging.error("Erro ao capturar frame da câmera.")
                camera_label.after(10, update_frame_with_borders)
                return

            frame = cv2.flip(frame, 1)

            # Atualiza a visualização da câmera
            img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(img)
            imgtk = ImageTk.PhotoImage(image=img)
            camera_label.imgtk = imgtk
            camera_label.configure(image=imgtk)

            # Processa landmarks e bordas a cada 5 frames
            if frame_counter % 5 == 0:
                try:
                    draw_border_lines(frame)
                    results = face_mesh.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                    threading.Thread(target=process_landmarks, args=(frame, results), daemon=True).start()
                except Exception as e:
                    logging.error(f"Erro durante processamento de frame: {e}")

            frame_counter += 1
            camera_label.after(10, update_frame_with_borders)

        update_frame_with_borders()
    else:
        messagebox.showerror("Erro", "Caminho do jogo não configurado ou inválido.")
        logging.error("Caminho do jogo inválido ou arquivo não encontrado.")


def calibrate():
    global calibration_data, cap, face_mesh, mp_drawing, mp_drawing_styles

    cap = cv2.VideoCapture(0)
    face_mesh, mp_drawing, mp_drawing_styles = setup_mediapipe()
    ear_mean, ear_std = calibrate_blinks(face_mesh, cap, left_eye_indices, right_eye_indices)

    if ear_mean and ear_std:
        calibration_data = {"EAR Mean": ear_mean, "EAR Std": ear_std}
        logging.info("Calibração", "Calibração realizada com sucesso!")
        cap.release()

        with open("calibration_data.json", "w") as outfile:
            json.dump(calibration_data, outfile)

        start_main_screen()

    else:
        show_temp_message("Erro", "Falha na calibração!")
        cap.release()

def show_temp_message(title, message, duration=2000):

    temp_window = tk.Toplevel()
    temp_window.title(title)
    label = tk.Label(temp_window, text=message, padx=10, pady=10)
    label.pack()

    temp_window.after(duration, temp_window.destroy)



def start_camera_with_control():
    global cap, face_mesh, calibration_data, cursor_coords
    global left_eye_holding_click, right_eye_holding_click
    global left_eye_was_closed, right_eye_was_closed
    global last_left_click_time, last_right_click_time
    global left_eye_close_duration, right_eye_close_duration

    cap = cv2.VideoCapture(0)
    face_mesh, mp_drawing, mp_drawing_styles = setup_mediapipe()

    EYE_AR_THRESH = calibration_data["EAR Mean"] - (0.25 * calibration_data["EAR Std"])

    def update_frame():
        global cursor_coords
        global left_eye_holding_click, right_eye_holding_click
        global left_eye_was_closed, right_eye_was_closed
        global last_left_click_time, last_right_click_time
        global left_eye_close_duration, right_eye_close_duration

        ret, frame = cap.read()
        if ret:
            frame = cv2.flip(frame, 1)
            draw_border_lines(frame)
            results = face_mesh.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

            if results.multi_face_landmarks:
                for face_landmarks in results.multi_face_landmarks:
                    landmarks = face_landmarks.landmark

                    nose_x = CAMERA_WIDTH - int(landmarks[2].x * CAMERA_WIDTH)
                    nose_y = int(landmarks[2].y * CAMERA_HEIGHT)
                    cursor_coords = move_cursor(cursor_coords, (nose_x, nose_y), sensitivity)

                    left_eye = [(landmarks[i].x, landmarks[i].y) for i in left_eye_indices]
                    right_eye = [(landmarks[i].x, landmarks[i].y) for i in right_eye_indices]
                    left_ear = eye_aspect_ratio(left_eye)
                    right_ear = eye_aspect_ratio(right_eye)

                    current_time = time.time()

                    left_eye_is_closed = left_ear < EYE_AR_THRESH
                    right_eye_is_closed = right_ear < EYE_AR_THRESH

                    if left_eye_is_closed and not right_eye_is_closed:

                        if not left_eye_was_closed:
                            left_eye_close_duration = current_time
                        elif current_time - left_eye_close_duration > min_close_duration:
                            if not left_eye_holding_click and current_time - last_left_click_time > CLICK_INTERVAL:
                                pydirectinput.mouseDown(button='left')
                                last_left_click_time = current_time
                                left_eye_holding_click = True
                    else:
                        if left_eye_holding_click:
                            pydirectinput.mouseUp(button='left')
                            left_eye_holding_click = False

                    if right_eye_is_closed and not left_eye_is_closed:

                        if not right_eye_was_closed:
                            right_eye_close_duration = current_time
                        elif current_time - right_eye_close_duration > min_close_duration:
                            if not right_eye_holding_click and current_time - last_right_click_time > CLICK_INTERVAL:
                                pydirectinput.mouseDown(button='right')
                                last_right_click_time = current_time
                                right_eye_holding_click = True
                    else:
                        if right_eye_holding_click:
                            pydirectinput.mouseUp(button='right')
                            right_eye_holding_click = False

                    left_eye_was_closed = left_eye_is_closed
                    right_eye_was_closed = right_eye_is_closed

            img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(img)
            imgtk = ImageTk.PhotoImage(image=img)
            camera_label.imgtk = imgtk
            camera_label.configure(image=imgtk)

        camera_label.after(10, update_frame)

    update_frame()


def start_main_screen():
    global root, camera_label

    if not root:
        root = tk.Tk()
    else:
        for widget in root.winfo_children():
            widget.destroy()

    root.title("ZenzeléPlay")
    root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

    camera_label = tk.Label(root, width=CAMERA_WIDTH, height=CAMERA_HEIGHT)
    camera_label.pack(pady=10)

    start_button = tk.Button(root, text="JOGAR", command=start_game, bg="gray", fg="white", width=40, height=2)
    start_button.pack(pady=5)

    calibrate_button = tk.Button(root, text="CALIBRAGEM DA PISCADA", command=calibrate, bg="gray", fg="white", width=40, height=2)
    calibrate_button.pack(pady=5)

    config_button = tk.Button(root, text="ADICIONAR CAMINHO DO JOGO", command=configure_game_path, bg="gray", fg="white", width=40, height=2)
    config_button.pack(pady=5)

    start_camera_with_control()

    root.mainloop()

    cap.release()
    cv2.destroyAllWindows()


def run_interface():
    global calibration_data

    try:
        with open("calibration_data.json", "r") as infile:
            calibration_data = json.load(infile)
    except FileNotFoundError:
        calibrate()
        return

    start_main_screen()