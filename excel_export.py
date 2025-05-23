from openpyxl import Workbook, load_workbook
from typing import List
import os
from datetime import datetime

def displacement_export(calculations_list, project_number=None):
    folder = "excel_reports"
    os.makedirs(folder, exist_ok=True)
    
    # Create filename with project number and date
    project_name = project_number if project_number and project_number.strip() else "Без названия"
    current_date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(folder, f"{project_name}_{current_date}.xlsx")
    
    # Create new workbook
    wb = Workbook()
    ws = wb.active
    
    # Add headers
    ws.append([
        "Тип судна", "Проект", "Водоизмещение (D), т", "Год", "Количество судов одного проекта в год",
        "Порядковый номер в серии","Удельная трудоемкость (t), чел.ч/т", "Проектная трудоемкость (T), чел.ч",
        "С учетом Kt, чел.ч", "С учетом Kn, чел.ч", "С учетом Ki, чел.ч"
    ])

    # Add all calculations
    for calculation in calculations_list:
        ws.append(calculation)

    # Save the file
    wb.save(filename)
    return filename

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
