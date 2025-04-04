import sys
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import filedialog
from typing import List


from calculations import calculate_t, calculate_T

DEFAULT_IMAGE_PATH = "shipMD.png"
ICON_PATH = "icon.png"

SHIP_TYPES: list[str] = [
    "Судно сухогрузное внутреннего плавания и смешанного (река-море)",
    "Баржи речные несамоходные",
    "Суда морские сухогрузные",
    "Суда морские сухогрузные для перевозки навалочных судов",
    "Суда морские сухогрузные с горизонтальным способом погрузки",
    "Суда морские контейнерные",
    "Танкеры морские",
    "Танкеры морские ледокольного типа",
    "Танкеры речные",
    "Газовозы"
]

def calculate():
    try:
        displacement = float(entry_displacement.get())
        ship_type = ship_type_var.get()

        if ship_type not in SHIP_TYPES:
            raise ValueError("Выберите корректный тип судна.")

        t = calculate_t(displacement, ship_type)  # удельная трудоемкость, чел.ч/т
        T = calculate_T(displacement, t)  # общая трудоемкость, чел.ч

        result_label.config(text=f"Результат проектной трудоемкости (T): {T:.2f} чел.ч")
        result_t_label.config(text=f"Результат удельной трудоемкости (t): {t:.2f} чел.ч/т")

    except ValueError as e:
        messagebox.showerror("Ошибка", f"Некорректный ввод: {e}")


def run_gui():
    global entry_displacement, entry_length, entry_width, entry_height, entry_draft, entry_year
    global ship_type_var, result_label, result_t_label, image_label

    root = tk.Tk()
    root.geometry("1000x600")
    root.title("Калькулятор трудоемкости строительства судов")

    # разделение экрана на две части
    left_frame = tk.Frame(root, padx=10, pady=10)
    right_frame = tk.Frame(root, padx=10, pady=10)
    # bottom_frame = tk.Frame(root, pady=20)

    left_frame.pack(side="left", fill="both", expand=True)
    right_frame.pack(side="right", fill="both", expand=True)
    # bottom_frame.pack(side="bottom", fill="x")

    # ввод данных (тип судна, водоизмещение, размерения и т.д.)
    ship_type_var = tk.StringVar()
    ttk.Label(left_frame, text="Тип судна:").pack(anchor="w")
    ship_menu = ttk.Combobox(left_frame, textvariable=ship_type_var, values=SHIP_TYPES, state="readonly")
    ship_menu.pack(anchor="w", fill="x", pady=5)

    ttk.Label(left_frame, text="Водоизмещение (D), т:").pack(anchor="w", pady=5)
    entry_displacement = ttk.Entry(left_frame)
    entry_displacement.pack(anchor="w", fill="x", pady=5)

    ttk.Label(left_frame, text="Длина (L), м:").pack(anchor="w", pady=5)
    entry_length = ttk.Entry(left_frame)
    entry_length.pack(anchor="w", fill="x", pady=5)

    ttk.Label(left_frame, text="Ширина (B), м:").pack(anchor="w", pady=5)
    entry_width = ttk.Entry(left_frame)
    entry_width.pack(anchor="w", fill="x", pady=5)

    ttk.Label(left_frame, text="Высота борта (H), м:").pack(anchor="w", pady=5)
    entry_height = ttk.Entry(left_frame)
    entry_height.pack(anchor="w", fill="x", pady=5)

    ttk.Label(left_frame, text="Осадка (T), м:").pack(anchor="w", pady=5)
    entry_draft = ttk.Entry(left_frame)
    entry_draft.pack(anchor="w", fill="x", pady=5)

    ttk.Label(left_frame, text="Год сдачи судна:").pack(anchor="w", pady=5)
    entry_year = ttk.Entry(left_frame)
    entry_year.pack(anchor="w", fill="x", pady=5)

    # изображение
    image = tk.PhotoImage(file=DEFAULT_IMAGE_PATH)
    image = image.subsample(2, 2)
    image_label = tk.Label(right_frame, image=image)
    image_label.image = image
    image_label.pack(pady=10)


    # расчет и результаты
    calc_button = ttk.Button(left_frame, text="Рассчитать", command=calculate)
    calc_button.pack(pady=10)

    result_label = ttk.Label(left_frame, text="Результат проектной трудоемкости (T): ")
    result_label.pack(pady=5)

    result_t_label = ttk.Label(left_frame, text="Результат удельной трудоемкости (t): ")
    result_t_label.pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    run_gui()
