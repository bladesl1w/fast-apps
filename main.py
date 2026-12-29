"""
Переустановил Windows, а нужные приложения лень скачивать?
С этой программой тебе всего лишь, нужно на кнопку и нужное приложение
скачается сразу же в директорию Downloads

>>> python main.py
"""


import tkinter as tk
from tkinter import ttk
from functions import (
    telegram, firefox, discord, happ, tg_proxy,
    vs_code, install_git, makutweaker, winrar, 
    windhawk, vmware, roblox, steam
  )

root = tk.Tk()
root.title("FastApps")
# root.geometry("545x580") If u want added row 5 for added button winrar
root.geometry("545x485")
root.attributes("-topmost", True)
root.resizable(False, False)

style = ttk.Style()
style.theme_use('vista')

# Основной контейнер с отступами
main_frame = ttk.Frame(root, padding=15)
main_frame.pack(fill=tk.BOTH, expand=True)

# Заголовок приложения
title_label = ttk.Label(main_frame, text="FastApps", font=("Arial", 15))
title_label.pack(pady=(0,10))

# Создание рамки "Меню" (LabelFrame)
menu_frame = ttk.LabelFrame(main_frame, text="Меню")
menu_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))


button_font = ("Arial", 10)
bg = "white"
relief = "groove"
width = 18
height = 4


telegram_btn = tk.Button(
    menu_frame,
    text="Download Telegram",
    command=telegram,
    font=button_font,
    bg=bg,
    relief=relief,
    width=18,
    height=4
  ).grid(row=0, column=0, sticky="w", padx=8, pady=8)

firefox_btn = tk.Button(
    menu_frame,
    text="Download Firefox",
    command=firefox,
    font=button_font,
    bg=bg,
    relief=relief,
    width=18,
    height=4
  ).grid(row=0, column=1, sticky="w", padx=8, pady=8)


discord_btn = tk.Button(
    menu_frame,
    text="Download Discord",
    command=discord,
    font=button_font,
    bg=bg,
    relief=relief,
    width=width,
    height=height
  ).grid(row=0, column=2, sticky="w", padx=8, pady=8)


happ_btn = tk.Button(
    menu_frame,
    text="Download Happ",
    command=happ,
    font=button_font,
    bg=bg,
    relief=relief,
    width=width,
    height=height
  ).grid(row=1, column=0, sticky="w", padx=8, pady=8)


TGproxy_btn = tk.Button(
    menu_frame,
    text="Download tg-proxy",
    command=tg_proxy,
    font=button_font,
    bg=bg,
    relief=relief,
    width=width,
    height=height
  ).grid(row=1, column=1, sticky="w", padx=8, pady=8)


windhawk_btn = tk.Button(
    menu_frame,
    text="Download WindHawk",
    command=windhawk,
    font=button_font,
    bg=bg,
    relief=relief,
    width=width,
    height=height
  ).grid(row=1, column=2, sticky="w", padx=8, pady=8)

line = tk.Frame(menu_frame, height=1, bg="#dcdcdc")
line.grid(row=2, column=0, columnspan=3, sticky="ew", padx=8, pady=8)

VSCode_btn = tk.Button(
    menu_frame,
    text="Download Visual Studio\nCode",
    command=vs_code,
    font=button_font,
    bg=bg,
    relief=relief,
    width=width,
    height=height
  ).grid(row=3, column=0, sticky="w", padx=8, pady=8)

git_btn = tk.Button(
    menu_frame,
    text="Install Git",
    command=install_git,
    font=button_font,
    bg=bg,
    relief=relief,
    width=width,
    height=height
  ).grid(row=3, column=1, sticky="w", padx=8, pady=8)

makutweaker_btn = tk.Button(
    menu_frame,
    text="Download MakuTweaker",
    command=makutweaker,
    font=button_font,
    bg=bg,
    relief=relief,
    width=width,
    height=height
  ).grid(row=3, column=2, sticky="w", padx=8, pady=8)


vmware_btn = tk.Button(
    menu_frame,
    text="Download VMware",
    command=vmware,
    font=button_font,
    bg=bg,
    relief=relief,
    width=width,
    height=height
  ).grid(row=4, column=0, sticky="w", padx=8, pady=8)

winrar_btn = tk.Button(
    menu_frame,
    text="Download WinRAR",
    command=winrar,
    font=button_font,
    bg=bg,
    relief=relief,
    width=width,
    height=height
  ).grid(row=4, column=1, sticky="w", padx=8, pady=8)

roblox_btn = tk.Button(
    menu_frame,
    text="Download Roblox",
    command=roblox,
    font=button_font,
    bg=bg,
    relief=relief,
    width=width,
    height=height
  ).grid(row=4, column=2, sticky="w", padx=8, pady=8)


steam_btn = tk.Button(
    menu_frame,
    text="Download Steam",
    command=steam,
    font=button_font,
    bg=bg,
    relief=relief,
    width=width,
    height=height
 ).grid(row=5, column=1, sticky="w", padx=8, pady=8)




if __name__ == "__main__":
  root.mainloop()
