#El flujo principal del programa que une a los dos anteriores. Ejemplos: Las lineas de codigo que dicen: "Paso 1: Llama a utils.py para cargar las firmas del txt. Paso 2: Llama a utils.py para leer el HTML. Paso 3: Meteles esos datos a algoritm-KMP.py. Paso 4: Imprime el resultado final en la pantalla de la terminal".

from pathlib import Path
from src.scoring import calcular_porcentaje_phishing

from src.algoritm_kmp import buscar_kmp
from src.utils import (
    cargar_archivo_sospechoso,
    cargar_firmas,
    cargar_url_remota,
)
from src.matrix_rain import matrix_rain, print_green, print_bright, banner, GREEN, BRIGHT_GREEN, RESET

BASE_DIR = Path(__file__).resolve().parent
RUTA_FIRMAS_DEFAULT = BASE_DIR / "data" / "firmas.txt"

"""
    Ejecuta KMP para cada firma sobre el contenido analizado.
    Retorna un diccionario {firma: [indices_de_coincidencia]}.
    """
def analizar_contenido(contenido: str, firmas: list[str], case_sensitive: bool = False) -> dict[str, list[int]]:
    texto_objetivo = contenido if case_sensitive else contenido.lower()
    hallazgos: dict[str, list[int]] = {}

    for firma in firmas:
        patron = firma if case_sensitive else firma.lower()
        if not patron:
            continue
        indices = buscar_kmp(texto_objetivo, patron)
        if indices:
            hallazgos[firma] = indices

    return hallazgos

"""Imprime un resumen legible de las coincidencias detectadas."""
def mostrar_reporte(origen: str, hallazgos: dict[str, list[int]], total_firmas: int) -> None:
    print()
    print_green("=" * 60)
    print_bright(f"  Objetivo analizado : {origen}")
    print_bright(f"  Firmas evaluadas   : {total_firmas}")
    print_green("=" * 60)

    if not hallazgos:
        print_green("[OK] No se encontraron coincidencias con las firmas cargadas.")
        return

    print_bright(f"[!] ALERTA: Se detectaron coincidencias en {len(hallazgos)} firma(s):\n")
    for firma, posiciones in hallazgos.items():
        print_green(f"  - Firma: '{firma}' | Coincidencias: {len(posiciones)} | Posiciones: {posiciones}")


def ejecutar_escaneo(firmas: list[str]) -> None:
    """Un ciclo completo de escaneo (menú + análisis + reporte)."""
    print()
    print_green("1. Analizar una URL remota")
    print_green("2. Analizar un archivo local (ej. HTML de prueba)")
    opcion = input(f"\n{GREEN}Selecciona una opcion (1 o 2): {RESET}").strip()

    if opcion == "1":
        url = input(f"{GREEN}Ingresa la URL completa (ej. https://ejemplo.com): {RESET}").strip()
        if not url:
            print_bright("[!] URL vacia.")
            return
        matrix_rain(duration=2.2, message="DESCARGANDO OBJETIVO...")
        contenido = cargar_url_remota(url)
        origen = url
    elif opcion == "2":
        ruta_str = input(f"{GREEN}Ingresa la ruta del archivo local: {RESET}").strip()
        if not ruta_str:
            print_bright("[!] Ruta vacia.")
            return
        ruta_local = Path(ruta_str)
        if not ruta_local.is_absolute():
            ruta_local = BASE_DIR / ruta_local
        matrix_rain(duration=1.8, message="CARGANDO ARCHIVO...")
        contenido = cargar_archivo_sospechoso(ruta_local)
        origen = str(ruta_local)
    else:
        print_bright("[!] Opcion no valida.")
        return

    if not contenido:
        print_bright("[!] No se pudo obtener contenido para analizar.")
        return

    if isinstance(contenido, list):
        contenido = "\n".join(contenido)

    # Efecto Matrix mientras corre el análisis KMP
    matrix_rain(duration=2.8, message="EJECUTANDO KMP... BUSCANDO FIRMAS...")

    hallazgos = analizar_contenido(contenido, firmas, case_sensitive=False)
    mostrar_reporte(origen, hallazgos, total_firmas=len(firmas))

    porcentaje, nivel = calcular_porcentaje_phishing(hallazgos, len(firmas))
    print()
    print_green("=" * 60)
    print_bright(f"  Indicador heurístico de phishing : {porcentaje}%  (Nivel: {nivel})")
    print_green("=" * 60)


def main() -> None:
    banner()

    firmas = cargar_firmas(RUTA_FIRMAS_DEFAULT)
    if not firmas:
        print_bright("[!] No hay firmas disponibles para analizar. Revisa data/firmas.txt.")
        return

    while True:
        ejecutar_escaneo(firmas)

        print()
        print_green("-" * 60)
        print_bright("  ¿Qué deseas hacer ahora?")
        print_green("  1. Realizar otro escaneo")
        print_green("  2. Salir del sistema")
        print_green("-" * 60)

        respuesta = input(f"\n{GREEN}Selecciona una opcion (1 o 2): {RESET}").strip()

        if respuesta == "1":
            print_green("\n[+] Reiniciando escáner...\n")
            continue
        elif respuesta == "2":
            print()
            print_green("=" * 60)
            print_bright("  [ SISTEMA FINALIZADO ]  Hasta la próxima.")
            print_green("=" * 60)
            print()
            break
        else:
            print_bright("[!] Opcion no valida. Cerrando sistema.")
            print()
            print_green("=" * 60)
            print_bright("  [ SISTEMA FINALIZADO ]")
            print_green("=" * 60)
            print()
            break


if __name__ == "__main__":
    main()
