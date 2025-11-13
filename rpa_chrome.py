import pyautogui
import time
import os

os.system("start chrome")
time.sleep(2.5)

pyautogui.write("Python RPA automation example", interval=0.05)
pyautogui.press("enter")

time.sleep(3)

