# Chrome RPA Automation Project

A simple Python RPA script using PyAutoGUI to open Google Chrome, type a search query, and submit it automatically.

## Features
* Opens Google Chrome
* Automatically types a Google search
* Presses Enter to execute the search

## How to Run
```bash
pip install pyautogui
python rpa_chrome.py
```

⚠ IMPORTANT:
Do not touch mouse or keyboard during execution.  
Chrome must open correctly using the command `start chrome`.

## Code
```python
import pyautogui
import time
import os

os.system("start chrome")
time.sleep(2.5)

pyautogui.write("Python RPA automation example", interval=0.05)
pyautogui.press("enter")

time.sleep(3)
```

## Technologies
* Python
* PyAutoGUI
* Desktop RPA
