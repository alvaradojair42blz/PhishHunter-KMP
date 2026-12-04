#Que va aqui? unicamente las funciones

from pathlib import Path
import requests

MAX_BYTES_DEFAULT = 5 * 1024 * 1024  # 5 MB

"""QUE HACE ESTA FUNCION?
    Carga el contenido de un archivo sospechoso desde el disco como texto plano.
    """
def cargar_archivo_sospechoso(ruta_archivo) -> str:
    ruta = Path(ruta_archivo)
    if not ruta.exists() or not ruta.is_file():
        print(f"[!] Error: No se encontro el archivo sospechoso en '{ruta}'.")
        return ""

    try:
        return ruta.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        print(f"[!] Error al leer el archivo sospechoso '{ruta}': {e}")
        return ""


"""QUE HACE ESTA FUNCION?
    Carga líneas no vacías ni comentarios desde un archivo de texto.
    """
def cargar_lineas_archivo(ruta_archivo) -> list[str]:
    ruta = Path(ruta_archivo)
    contenido = []
    try:
        with ruta.open("r", encoding="utf-8") as archivo:
            for linea in archivo:
                limpia = linea.rstrip("\r\n")
                if not limpia.strip() or limpia.lstrip().startswith("#"):
                    continue
                contenido.append(limpia)
        return contenido
    except OSError as e:
        print(f"[!] Error al leer el archivo sospechoso '{ruta}': {e}")
        return []


"""QUE HACE ESTA FUNCION?
    Lee un archivo de firmas (una por línea), ignora líneas vacías
    y comentarios que empiezan con '#', y devuelve la lista limpia.
    """
def cargar_firmas(ruta_firmas: Path) -> list[str]:
    try:
        lineas = ruta_firmas.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        print(f"[!] No se pudo leer el archivo de firmas '{ruta_firmas}': {exc}")
        return []

    firmas: list[str] = []
    for linea in lineas:
        firma = linea.strip()
        if not firma or firma.startswith("#"):
            continue
        firmas.append(firma)

    return firmas


""" QUE HACE ESTA FUNCION?
    Descarga el contenido HTML de una URL de forma segura y pasiva,
    con limite de tamano para evitar saturar la memoria.
    """
def cargar_url_remota(url, timeout=10, max_bytes=MAX_BYTES_DEFAULT):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    try:
        with requests.get(url, headers=headers, timeout=timeout, stream=True) as respuesta:
            if respuesta.status_code != 200:
                print(f"[!] Advertencia: Respuesta HTTP {respuesta.status_code} para '{url}'.")
                return ""

            
            content_length = respuesta.headers.get("Content-Length")
            if content_length is not None:
                try:
                    if int(content_length) > max_bytes:
                        print(f"[!] Advertencia: Contenido excede el límite de {max_bytes} bytes (Content-Length).")
                        return ""
                except ValueError:
                    pass

            '''QUE HACE ESTA FUNCION? 

            Lee el contenido en chunks para evitar cargar todo en memoria.'''
            chunks = []
            bytes_leidos = 0
            for chunk in respuesta.iter_content(chunk_size=65536):
                if not chunk:
                    continue
                bytes_leidos += len(chunk)
                if bytes_leidos > max_bytes:
                    print(f"[!] Advertencia: Se supero el limite de {max_bytes} bytes durante la descarga.")
                    return ""
                chunks.append(chunk)

            encoding = respuesta.encoding or "utf-8"
            return b"".join(chunks).decode(encoding, errors="replace")

    except requests.exceptions.Timeout:
        print(f"[!] Error: Tiempo de espera agotado ({timeout}s) al conectar con '{url}'.")
        return ""
    except requests.exceptions.RequestException as e:
        print(f"[!] Error de red al consultar '{url}': {e}")
        return ""