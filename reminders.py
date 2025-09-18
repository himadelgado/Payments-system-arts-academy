import sqlite3
from datetime import datetime, timedelta

DB = "academia.db"

def pagos_pendientes():
    conn = sqlite3.connect(DB)
    hoy = datetime.now().date()
    limite = hoy - timedelta(days=30)

    rows = conn.execute("""
        SELECT e.nombre_completo, MAX(p.fecha)
        FROM estudiantes e
        LEFT JOIN pagos p ON e.cedula = p.estudiante_cedula
        GROUP BY e.nombre_completo
        HAVING MAX(p.fecha) IS NULL OR MAX(p.fecha) < ?
    """, (limite,)).fetchall()
    conn.close()

    print("📌 Pagos pendientes:")
    if not rows:
        print("Todos están al día ✅")
    else:
        for r in rows:
            print(f"{r[0]} - último pago: {r[1]}")

if __name__ == "__main__":
    pagos_pendientes()
