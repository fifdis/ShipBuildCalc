#coding: utf-8
import math
from database import get_formula_by_ship_name, get_year_coefficient_by_year, get_kn_coefficient_by_ships_per_year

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

def calculate_T_with_year_coefficient(T: float, year: int) -> float:
    kt = get_year_coefficient_by_year(year)
    return T * kt


def calculate_T_with_ships_per_year(T_kt: float, displacement: float, ships_per_year: int) -> float:
    kn = get_kn_coefficient_by_ships_per_year(displacement, ships_per_year)
    return T_kt * kn



