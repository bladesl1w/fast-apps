import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("FastApps")
root.geometry("600x320")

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



if __name__ == "__main__":
  root.mainloop()