import pyautogui
import time
from win32api import GetSystemMetrics
from win32gui import GetForegroundWindow, GetWindowText

pyautogui.FAILSAFE = False

width = GetSystemMetrics(0)
height = GetSystemMetrics(1)

print("Click Start")
pyautogui.click(1, height - 5)
time.sleep(0.5)

print("Type SalesMate +")
pyautogui.write("SalesMate +")
time.sleep(0.5)
# Wait until SalesMate+ is foreground window
print("Waiting for SalesMate+ window...")
pyautogui.press('enter')
time.sleep(6)

pyautogui.press('enter')
pyautogui.hotkey('ctrl', 'a')
pyautogui.press(['tab'] * 2)

pyautogui.write("Maninder", interval=0.4)
pyautogui.press('tab')

pyautogui.write('Singh', interval=0.1)
pyautogui.press('tab')

pyautogui.write('Mr', interval=0.1)
pyautogui.press('tab')

pyautogui.write('Punjab', interval=0.1)
pyautogui.press('tab')

pyautogui.write('87347856475', interval=0.1)
pyautogui.press('tab')

pyautogui.write("maninder.kts@gmail.com", 0.1)
pyautogui.press('tab')

pyautogui.press(['tab'] * 8)

pyautogui.press('enter')
pyautogui.press('enter')

# pyautogui.press("enter",1,10)
