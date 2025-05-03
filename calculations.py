#coding: utf-8

import math
from database import get_formula_by_ship_name

def evaluate_formula(formula_str: str, D: float) -> float:
    allowed_names = {
        'log': math.log,
        'pow': math.pow,
        'D': D
    }
    return eval(formula_str, {"__builtins__": None}, allowed_names)

def calculate_t(displacement: float, ship_type: str) -> float:
    formula = get_formula_by_ship_name(ship_type)
    if not formula:
        raise ValueError(f"Формула не найдена для типа судна: {ship_type}")
    return evaluate_formula(formula, displacement)

def calculate_T(displacement: float, t: float) -> float:
    return displacement * t

