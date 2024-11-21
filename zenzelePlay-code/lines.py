import cv2
import pydirectinput
left_pressed = False
right_pressed = False
up_pressed = False
down_pressed = False

def draw_border_lines(image, border_thickness=100, color=(0, 0, 255)):

    height, width, _ = image.shape
    cv2.line(image, (border_thickness, 0), (border_thickness, height), color, 2)  # Esquerda
    cv2.line(image, (width - border_thickness, 0), (width - border_thickness, height), color, 2)  # Direita
    cv2.line(image, (0, border_thickness), (width, border_thickness), color, 2)  # Superior
    cv2.line(image, (0, height - border_thickness), (width, height - border_thickness), color, 2)  # Inferior

def handle_border_commands(landmarks, image_shape, border_thickness=100):

    global left_pressed, right_pressed, up_pressed, down_pressed

    height, width, _ = image_shape
    min_x = min(landmark.x for landmark in landmarks) * width
    max_x = max(landmark.x for landmark in landmarks) * width
    min_y = min(landmark.y for landmark in landmarks) * height
    max_y = max(landmark.y for landmark in landmarks) * height

    if min_x <= border_thickness:
        if not right_pressed:
            pydirectinput.keyDown('d')
            right_pressed = True
    else:
        if right_pressed:
            pydirectinput.keyUp('d')
            right_pressed = False

    if max_x >= width - border_thickness:
        if not left_pressed:
            pydirectinput.keyDown('a')
            left_pressed = True
    else:
        if left_pressed:
            pydirectinput.keyUp('a')
            left_pressed = False

    if min_y <= border_thickness:
        if not up_pressed:
            pydirectinput.keyDown('w')
            up_pressed = True
    else:
        if up_pressed:
            pydirectinput.keyUp('w')
            up_pressed = False

    if max_y >= height - border_thickness:
        if not down_pressed:
            pydirectinput.keyDown('s')
            down_pressed = True
    else:
        if down_pressed:
            pydirectinput.keyUp('s')
            down_pressed = False
