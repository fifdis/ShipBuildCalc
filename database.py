import psycopg2
from psycopg2 import sql

def get_conn():
    return psycopg2.connect(
        dbname="your_db",
        user="your_user",
        password="your_password",
        host="localhost",
        port=5432
    )
def get_formula_by_ship_name(conn, ship_name: str) -> str:
    with conn.cursor() as cur:
        cur.execute("""
            SELECT f.formula
            FROM formulas f
            JOIN shiptypes s ON f.shiptype_id = s.id
            WHERE s.name = %s AND f.shipwork_id = 1
        """, (ship_name,))
        result = cur.fetchone()
        return result[0] if result else None


cursor = conn.cursor()
res = get_formula_by_ship_name(conn, "Баржи речные несамоходные")
print(res)
cursor.close()
conn.close()