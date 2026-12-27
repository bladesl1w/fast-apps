"""

Переустановил Windows, а нужные приложения лень скачивать?
Нажимаешь на кнопку и нужное приложение
сразу устанавливается, после загрузки в директорию .\Downloads


>>> python main.py

"""


import tkinter as tk
from tkinter import ttk
from functions import telegram, firefox

root = tk.Tk()
root.title("FastApps")
root.geometry("600x400")
root.attributes("-topmost", True)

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


# Конфигурация сетки внутри LabelFrame
menu_frame.columnconfigure(0, weight=1)
menu_frame.columnconfigure(1, weight=1)

# Стабилизация шрифта для кнопок
button_font = ("Arial", 10)
bg = "white"
relief = "groove"

telegram_btn = tk.Button(
    menu_frame,
    text="Download Telegram",
    command=telegram,
    font=button_font,
    bg=bg,
    relief=relief,
    width=25,
    height=4
  )
telegram_btn.grid(row=0, column=0, sticky="w", padx=8, pady=8)

firefox_btn = tk.Button(
    menu_frame,
    text="Download Firefox",
    command=firefox,
    font=button_font,
    bg=bg,
    relief=relief,
    width=25,
    height=4
  )
firefox_btn.grid(row=0, column=1, sticky="w", padx=8, pady=8)


if __name__ == "__main__":
  root.mainloop()