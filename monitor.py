import platform
import subprocess
from datetime import datetime

ARCHIVO_EQUIPOS = "equipos.txt"
ARCHIVO_LOG = "registro.log"

def hace_ping(equipo):
    # En Windows la opción es -n, en Linux y Mac es -c
    opcion = "-n" if platform.system() == "Windows" else "-c"
    resultado = subprocess.run(
        ["ping", opcion, "1", equipo],
        capture_output=True,
        text=True,
    )
    salida = resultado.stdout.lower()
    # Una respuesta real trae "ttl=" en la salida
    return "ttl=" in salida

def monitorear():
    with open(ARCHIVO_EQUIPOS, "r") as f:
        equipos = [linea.strip() for linea in f if linea.strip()]

    momento = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(ARCHIVO_LOG, "a", encoding="utf-8") as log:
        log.write(f"--- Revisión {momento} ---\n")
        for equipo in equipos:
            estado = "EN LÍNEA" if hace_ping(equipo) else "SIN RESPUESTA"
            linea = f"{equipo}: {estado}"
            print(linea)
            log.write(linea + "\n")
        log.write("\n")

if __name__ == "__main__":
    monitorear()