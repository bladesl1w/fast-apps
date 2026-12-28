import subprocess
import webbrowser
import ctypes
import os
import urllib.request
import tempfile



def telegram():
  """ Скачивает мессенджер Telegram """
  
  webbrowser.open("https://telegram.org/dl/desktop/win64")


def firefox():
  """ Скачивает браузер Firefox """
  
  return subprocess.Popen("start https://www.firefox.com/thanks/", shell=True)
 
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
  

def discord():
  """ Скачивает Discord """
  
  webbrowser.open("https://discord.com/api/downloads/distributions/app/installers/latest?channel=stable&platform=win&arch=x64")


def happ():
  """ Скачивает Happ """
  webbrowser.open("https://github.com/Happ-proxy/happ-desktop/releases/")


def tg_proxy():
  """ Скачивает Proxy для Telegram """
  webbrowser.open("https://github.com/Flowseal/tg-ws-proxy/releases")


def vs_code():
  """ Скачивает VSCode"""
  webbrowser.open("https://www.mediafire.com/file/87hs5uz2jcv9gzx/VSCodeUserSetup-x64-1.147.0.exe/file")


def winrar():
  """ Скачивает WinRAR """
  webbrowser.open("https://www.win-rar.com/download.html?&L=0")


def install_git():
  """ Устанавливает Git """
  
  import threading
  
  download_url = "https://github.com/git-for-windows/git/releases"
  command = [
    "cmd",
    "/c",
    "winget",
    "install",
    "--id",
    "Git.Git",
    "-e",
    "--source",
    "winget",
    "--accept-package-agreements",
    "--accept-source-agreements",
  ]
  
  def run_async():
    try:
      process = subprocess.run(
        command,
        creationflags=subprocess.CREATE_NEW_CONSOLE
      )
      return_code = process.wait()
      if return_code == 9009:
        webbrowser.open(download_url)
      elif return_code != 0:
        ctypes.windll.user32.MessageBoxW(
          0, f"Ошибка при установке (код {return_code}).", "Внимание", 0 + 16
        )
      
    except FileNotFoundError:
      webbrowser.open(download_url)
      
  threading.Thread(target=run_async, daemon=True).start()

  
def makutweaker():
  """ Скачивает MakuTweaker """
  
  webbrowser.open("https://www.mediafire.com/file/e1lsfzzc1bnn94g/MakuTweaker+5.8.7+Setup.exe/file")


def windhawk():
  """ Скачивает WindHawk"""
  
  webbrowser.open("https://ramensoftware.com/downloads/windhawk_setup.exe")
  
  
def vmware():
  """Скачивает VMware"""
  
  webbrowser.open("https://dl.comss.org/download/VMware-Workstation-Full-26H2-25993741.exe")


def roblox():
  """ Скачивает Roblox """
  
  webbrowser.open("https://www.roblox.com/download/client?os=win&renderingPlatform=nextjs")


def steam():
  """ Скачивает Steam """
  
  webbrowser.open("https://cdn.fastly.steamstatic.com/client/installer/SteamSetup.exe")