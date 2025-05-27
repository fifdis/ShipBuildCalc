import json
import os
from datetime import datetime

def displacement_export_json(calculations_list, project_number=None):
    folder = "json_reports"
    os.makedirs(folder, exist_ok=True)
    
    project_name = project_number if project_number and project_number.strip() else "Без названия"
    current_date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(folder, f"{project_name}_{current_date}.json")
    
    headers = [
        "Тип судна", "Проект", "Водоизмещение (D), т", "Год", 
        "Количество судов одного проекта в год", "Порядковый номер в серии",
        "Удельная трудоемкость (t), чел.ч/т", "Проектная трудоемкость (T), чел.ч",
        "С учетом Kt, чел.ч", "С учетом Kn, чел.ч", "С учетом Ki, чел.ч"
    ]
    
    json_data = []
    for calculation in calculations_list:
        calculation_dict = dict(zip(headers, calculation))
        json_data.append(calculation_dict)
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(json_data, f, ensure_ascii=False, indent=4)
    
    return filename
