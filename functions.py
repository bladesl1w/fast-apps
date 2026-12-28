import subprocess
import webbrowser
import ctypes
import os
import urllib.request
import tempfile

def telegram():
  """ Скачивает мессенджер Telegram """
  
  try:
    return subprocess.Popen("start https://telegram.org/dl/desktop/win64", shell=True, creationflags=subprocess.CREATE_NO_WINDOW)
  except Exception as e:
    return ctypes.windll.user32.MessageBoxW(0, f"Критическая ошибка {e}!", "Внимание!", 0 + 16)



def firefox():
  """ Скачивает браузер Firefox """
  
  return subprocess.Popen("start https://download.mozilla.org/?product=firefox-stub&os=win&lang=ru", shell=True)
 
  """ Если нужно чтобы файл открывался сам, при скачивании """
  # download_url = "https://download.mozilla.org/?product=firefox-stub&os=win&lang=ru"
  # back_url = "https://www.firefox.com/thanks/"
  
  # installer_path  = os.path.join(tempfile.gettempdir(), "Firefox_Installer.exe")
  
  # try:
  #   urllib.request.urlretrieve(download_url, installer_path)
  #   subprocess.run([installer_path], check=True)  
  # except Exception:
  #   webbrowser.open(back_url)
  # finally:
  #   try:
  #     if os.path.exists(installer_path):
  #       os.remove(installer_path)
  #   except OSError:
  #     pass