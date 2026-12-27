import subprocess
import webbrowser
import ctypes


def telegram():
  try:
    return subprocess.Popen("start https://telegram.org/dl/desktop/win64", shell=True, creationflags=subprocess.CREATE_NO_WINDOW)
  except Exception as e:
    return ctypes.windll.user32.MessageBoxW(0, f"Критическая ошибка {e}!", "Внимание!", 0 + 16)


