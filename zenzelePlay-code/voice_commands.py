import time
import speech_recognition as sr
import keyboard
import threading
import logging
import os
recognizer = sr.Recognizer()
shift_locked = False
jump_locked = False
ctrl_locked = False
running_locked = False
move_forward_locked = False
move_backward_locked = False


def recognize_voice_loop():
    global jump_locked, shift_locked, ctrl_locked, running_locked, move_forward_locked, move_backward_locked

    while True:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)
            try:
                voice_command = recognizer.recognize_google(audio, language='pt-BR').lower()
                logging.info("Fala: " + voice_command)

                if "acabou a play" in voice_command:
                    logging.info("Comando de encerramento detectado. Encerrando aplicação...")
                    os._exit(0)

                if "fica agachado" in voice_command:
                    if not shift_locked:
                        keyboard.press('shift')
                        shift_locked = True
                        logging.info("Shift pressionado e mantido")

                if "fica pulando" in voice_command:
                    if not jump_locked:
                        keyboard.press('space')
                        jump_locked = True
                        logging.info("Espaço pressionado e mantido")

                elif "menu" in voice_command:
                    keyboard.press_and_release('e')
                    logging.info("Tecla E pressionada")

                elif "sair" in voice_command:
                    keyboard.press_and_release('esc')
                    logging.info("Tecla Esc pressionada")

                elif "lixo" in voice_command:
                    keyboard.press_and_release('q')
                    logging.info("Tecla Q pressionada")

                elif "pulo" in voice_command:
                    keyboard.press('space')
                    time.sleep(0.5)
                    keyboard.release('space')
                    logging.info("Espaço pressionado para pular")

                elif "agachar" in voice_command:
                    if shift_locked:
                        keyboard.release('shift')
                        shift_locked = False
                        logging.info("Shift liberado")
                    else:
                        keyboard.press('shift')
                        time.sleep(0.5)
                        keyboard.release('shift')
                        logging.info("Shift pressionado")

                elif "correr" in voice_command:
                    if not running_locked:
                        keyboard.press('w')
                        keyboard.press('ctrl')
                        running_locked = True
                        logging.info("Correndo (W + Ctrl)")

                elif "andar frente" in voice_command:
                    if not move_forward_locked:
                        keyboard.press('w')
                        move_forward_locked = True
                        logging.info("Andando para frente (W pressionado)")

                elif "andar atrás" in voice_command:
                    if not move_backward_locked:
                        keyboard.press('s')
                        move_backward_locked = True
                        logging.info("Andando para trás (S pressionado)")

                elif "parou" in voice_command:
                    if running_locked:
                        keyboard.release('w')
                        keyboard.release('ctrl')
                        running_locked = False
                        logging.info("Parou de correr")

                    if move_forward_locked:
                        keyboard.release('w')
                        move_forward_locked = False
                        logging.info("Parou de andar para frente")

                    if move_backward_locked:
                        keyboard.release('s')
                        move_backward_locked = False
                        logging.info("Parou de andar para trás")

                    if jump_locked:
                        keyboard.release('space')
                        jump_locked = False
                        logging.info("Parou de pular")

                if "um" in voice_command or "1" in voice_command:
                    keyboard.press_and_release('1')
                    logging.info("Número 1 pressionado")

                elif "dois" in voice_command or "2" in voice_command:
                    keyboard.press_and_release('2')
                    logging.info("Número 2 pressionado")

                elif "três" in voice_command or "3" in voice_command:
                    keyboard.press_and_release('3')
                    logging.info("Número 3 pressionado")

                elif "quatro" in voice_command or "4" in voice_command:
                    keyboard.press_and_release('4')
                    logging.info("Número 4 pressionado")

                elif "cinco" in voice_command or "5" in voice_command:
                    keyboard.press_and_release('5')
                    logging.info("Número 5 pressionado")

                elif "seis" in voice_command or "6" in voice_command:
                    keyboard.press_and_release('6')
                    logging.info("Número 6 pressionado")

                elif "sete" in voice_command or "7" in voice_command:
                    keyboard.press_and_release('7')
                    logging.info("Número 7 pressionado")

                elif "oito" in voice_command or "8" in voice_command:
                    keyboard.press_and_release('8')
                    logging.info("Número 8 pressionado")

                elif "nove" in voice_command or "9" in voice_command:
                    keyboard.press_and_release('9')
                    logging.info("Número 9 pressionado")

            except sr.UnknownValueError:
                logging.info("Não foi possível entender o áudio")
            except sr.RequestError as e:
                logging.info(f"Erro ao acessar o serviço de reconhecimento de voz: {e}")


def start_voice_thread():
    voice_thread = threading.Thread(target=recognize_voice_loop)
    voice_thread.daemon = True
    voice_thread.start()
