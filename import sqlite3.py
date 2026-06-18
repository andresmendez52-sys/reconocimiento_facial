import sqlite3
import cv2




# ---------- BASE DE DATOS ----------
conexion = sqlite3.connect("asistencia.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS alumnos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    matricula TEXT UNIQUE,
    nombre TEXT
)
""")

try:
    cursor.execute(
        "INSERT INTO alumnos(matricula,nombre) VALUES (?,?)",
        ("12345", "Andres")
    )
except sqlite3.IntegrityError:
    print("El alumno ya existe")

conexion.commit()
conexion.close()


def menu():
    print("\n=== SISTEMA DE ASISTENCIA ===")
    print("1. Registrar alumno")
    print("2. Tomar fotos")
    print("3. Pasar asistencia")
    print("4. Mostrar alumnos")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    return opcion


while True:
    opcion = menu()

    match opcion:
        case "1":
            registrarAlumno()

        case "2":
            #tomarFotos()
            break

        case "3":
            break
            #pasarAsistencia()

        case "4":
            mostrarAlumnos()

        case "5":
            break



# ---------- CAMARA ----------
camara = cv2.VideoCapture(0)

contador = 1

while True:
    ret, frame = camara.read()

    if not ret:
        break

    cv2.imshow("Camara", frame)

    tecla = cv2.waitKey(1)

    if tecla == ord('f'):
        nombre = f"foto_{contador}.jpg"
        cv2.imwrite(nombre, frame)
        print(f"Foto guardada: {nombre}")
        contador += 1

    elif tecla == 27:  # ESC
        break

camara.release()
cv2.destroyAllWindows()

def registrarAlumno():
    matricula = input("Matricula: ")
    nombre = input("Nombre: ")

    conexion = sqlite3.connect("asistencia.db")
    cursor = conexion.cursor()

    try:
        cursor.execute(
            "INSERT INTO alumnos(matricula,nombre) VALUES (?,?)",
            (matricula, nombre)
        )

        conexion.commit()
        print("Alumno registrado")

    except sqlite3.IntegrityError:
        print("La matrícula ya existe")

    conexion.close()

def mostrarAlumnos():
    conexion = sqlite3.connect("asistencia.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM alumnos")

    alumnos = cursor.fetchall()

    for alumno in alumnos:
        print(alumno)

    conexion.close()

