from openpyxl import Workbook, load_workbook
from typing import List
import os

def displacement_export(parameters_list):
    folder = "excel_reports"
    os.makedirs(folder, exist_ok=True)
    filename = os.path.join(folder, "0results.xlsx")
    file_exists = os.path.exists(filename)

    if file_exists:
        wb = load_workbook(filename)
        ws = wb.active
    else:
        wb = Workbook()
        ws = wb.active
        ws.append([
            "Тип судна", "Проект", "Водоизмещение (D), т", "Год", "Количество судов одного проекта в год",
            "Порядковый номер в серии","Удельная трудоемкость (t), чел.ч/т", "Проектная трудоемкость (T), чел.ч",
            "С учетом Kt, чел.ч", "С учетом Kn, чел.ч", "С учетом Ki, чел.ч"
        ])

    ws.append(parameters_list)

    wb.save(filename)

def weights_export(parameters_list):
    folder = "excel_reports"
    os.makedirs(folder, exist_ok=True)
    filename = os.path.join(folder, "results.xlsx")
    file_exists = os.path.exists(filename)

    if file_exists:
        wb = load_workbook(filename)
        ws = wb.active
    else:
        wb = Workbook()
        ws = wb.active
        ws.append([
            "Тип судна", "Водоизмещение (D), т", "Год",
            "Удельная трудоемкость (t), чел.ч/т", "Проектная трудоемкость (T), чел.ч"
        ])

    ws.append(parameters_list)

    wb.save(filename)
