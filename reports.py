import sqlite3
import matplotlib.pyplot as plt

DB = "academia.db"

def pagos_por_estudiante():
    conn = sqlite3.connect(DB)
    rows = conn.execute("""
        SELECT e.nombre_completo, SUM(p.monto) 
        FROM pagos p
        JOIN estudiantes e ON p.estudiante_cedula = e.cedula
        GROUP BY e.nombre_completo
    """).fetchall()
    conn.close()

    if not rows:
        print("⚠️ No hay pagos registrados.")
        return

    nombres = [r[0] for r in rows]
    montos = [r[1] for r in rows]

    plt.bar(nombres, montos)
    plt.title("Pagos por estudiante")
    plt.ylabel("Monto total")
    plt.xticks(rotation=45)
    plt.show()

if __name__ == "__main__":
    pagos_por_estudiante()
