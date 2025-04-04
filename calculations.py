#coding: utf-8

import math

SPECIFIC_LABOR_CALCUS = {
    "Судно сухогрузное внутреннего плавания и смешанного (река-море)": lambda D: 603.13-65.01*math.log(D),
    "Баржи речные несамоходные": lambda D: 394.49*math.pow(D, -0.408),
    "Суда морские сухогрузные": lambda D: 533.75-53.87*math.log(D),
    "Суда морские сухогрузные для перевозки навалочных судов": lambda D: 510.11-44.8*math.log(D),
    "Суда морские сухогрузные с горизонтальным способом погрузки": lambda D: 181.41-0.0071*D,
    "Суда морские контейнерные": lambda D: 179171*math.pow(D, -0.892),
    "Танкеры морские": lambda D: 123.42-0.0025*D,
    "Танкеры морские ледокольного типа": lambda D: 168.12-0.0053*D,
    "Танкеры речные": lambda D: 325.13-0.0898*D,
    "Газовозы": lambda D: 913.66-79.18*math.log(D)

    }

def calculate_t(displacement: float, ship_type: str) -> float:
    specificLabor = SPECIFIC_LABOR_CALCUS.get(ship_type)
    return specificLabor(displacement)

def calculate_T(displacement: float, t: float) -> float:
    return displacement * t

