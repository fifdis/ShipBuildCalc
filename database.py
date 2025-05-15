import psycopg2

def get_conn():
    return psycopg2.connect(
        dbname="shipbuilding",
        user="postgres",
        password="ADSLsdkl525",
        host="localhost",
        port=5432
    )

def get_formula_by_ship_name(ship_name: str) -> str:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT f.formula
                FROM formulas f
                JOIN shiptypes s ON f.shiptype_id = s.id
                WHERE s.name = %s AND f.shipwork_id = 1
            """, (ship_name,))
            result = cur.fetchone()
            return result[0] if result else None
    finally:
        conn.close()

def get_ship_types():
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT name FROM shiptypes")
            return [row[0] for row in cur.fetchall()]
    finally:
        conn.close()

def get_year_coefficient_by_year(year: int) -> float:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT kt FROM year_coefficients WHERE year = %s", (year,))
            result = cur.fetchone()
            return result[0] if result else None
    finally:
        conn.close()

def get_kn_coefficient_by_ships_per_year(displacement: float, ships_per_year: int) -> float:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("""SELECT kn 
                        FROM annual_ship_count_coefficients 
                        WHERE amount = %s 
                        AND %s BETWEEN min_displacement AND max_displacement""", (ships_per_year, displacement, ))
            result = cur.fetchone()
            return result[0] if result else None
    finally:
        conn.close()

def get_ki_coefficient_by_series_number(displacement: float, series_number: int) -> float:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("""SELECT ki 
                        FROM seriality_coefficients 
                        WHERE serial_number = %s 
                        AND %s BETWEEN min_displacement AND max_displacement""", (series_number, displacement, ))
            result = cur.fetchone()
            return result[0] if result else None
    finally:
        conn.close()