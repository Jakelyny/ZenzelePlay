import pyautogui

def move_cursor(ema_coords, current_coords, sensitivity=5000, alpha=0.05):
    if ema_coords:
        ema_x = ema_coords[0] * (1 - alpha) + current_coords[0] * alpha
        ema_y = ema_coords[1] * (1 - alpha) + current_coords[1] * alpha

        current_mouse_x, current_mouse_y = pyautogui.position()

        diff_x = (ema_coords[0] - ema_x) * sensitivity
        diff_y = (ema_y - ema_coords[1]) * sensitivity

        new_mouse_x = current_mouse_x + diff_x
        new_mouse_y = current_mouse_y + diff_y

        pyautogui.moveTo(new_mouse_x, new_mouse_y)

        return (ema_x, ema_y)

    return current_coords


