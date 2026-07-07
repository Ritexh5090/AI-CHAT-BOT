#system for finding live coordinates on screen..

import pyautogui

while True:
    a=pyautogui.position()
    print(a)