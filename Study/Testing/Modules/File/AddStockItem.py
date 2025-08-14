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

print("Waiting for SalesMate+ window...")
pyautogui.press("enter")
time.sleep(6)

# Close Tip of the Day
pyautogui.press("enter")
time.sleep(0.5)

# Fill fields
pyautogui.hotkey('ctrl', 'n')
pyautogui.press(['tab'] * 3)
pyautogui.write("coconut oil", interval=0.2)
pyautogui.press('tab')
pyautogui.write('oil', interval=0.1)
pyautogui.press('tab')
pyautogui.write('50', interval=0.1)
pyautogui.press('tab')
pyautogui.write('Capilar Oil Pvt. Ltd.', interval=0.2)
pyautogui.press(['tab'] * 4)
pyautogui.write('300')
pyautogui.press('tab')
pyautogui.write('40')
pyautogui.press(['tab'] * 8)
pyautogui.press('enter')
