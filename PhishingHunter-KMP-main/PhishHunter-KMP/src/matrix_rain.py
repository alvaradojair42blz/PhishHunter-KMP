"""
Efecto visual estilo Matrix (lluvia de caracteres verdes).
No modifica la lógica del escáner, solo se usa para dar estilo hacker
mientras el programa procesa.
"""

import os
import sys
import time
import random
import shutil


# Colores ANSI
GREEN = "\033[92m"
BRIGHT_GREEN = "\033[1;92m"
DIM_GREEN = "\033[2;32m"
RESET = "\033[0m"
CLEAR = "\033[2J\033[H"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"


def _terminal_size():
    try:
        cols, rows = shutil.get_terminal_size(fallback=(80, 24))
        return max(40, cols), max(15, rows)
    except Exception:
        return 80, 24


def matrix_rain(duration: float = 2.5, message: str = "ANALIZANDO...") -> None:
    """
    Muestra una lluvia de caracteres estilo Matrix durante `duration` segundos.
    Luego limpia la pantalla y deja el mensaje de proceso.
    """
    cols, rows = _terminal_size()
    chars = "01アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲンABCDEFGHIJKLMNOPQRSTUVWXYZ#$%&@*"

    # Columnas con velocidad y posición aleatoria
    drops = [random.randint(-rows, 0) for _ in range(cols)]
    speeds = [random.uniform(0.3, 1.2) for _ in range(cols)]

    sys.stdout.write(HIDE_CURSOR + CLEAR)
    sys.stdout.flush()

    start = time.time()
    frame = 0

    try:
        while time.time() - start < duration:
            # Construir frame
            screen = [[" " for _ in range(cols)] for _ in range(rows - 1)]

            for x in range(cols):
                y = int(drops[x])
                if 0 <= y < rows - 1:
                    # Cabeza brillante
                    screen[y][x] = BRIGHT_GREEN + random.choice(chars) + RESET
                    # Cola más tenue
                    for trail in range(1, min(8, y + 1)):
                        ty = y - trail
                        if ty >= 0:
                            color = GREEN if trail < 4 else DIM_GREEN
                            screen[ty][x] = color + random.choice(chars) + RESET

                drops[x] += speeds[x]
                if drops[x] > rows + random.randint(5, 20):
                    drops[x] = random.randint(-15, -1)
                    speeds[x] = random.uniform(0.3, 1.2)

            # Mensaje centrado
            msg = f">>> {message} <<<"
            mid_row = (rows - 1) // 2
            mid_col = max(0, (cols - len(msg)) // 2)
            for i, ch in enumerate(msg):
                if mid_col + i < cols:
                    screen[mid_row][mid_col + i] = BRIGHT_GREEN + ch + RESET

            # Imprimir frame
            sys.stdout.write(CLEAR)
            for row in screen:
                sys.stdout.write("".join(row) + "\n")
            sys.stdout.flush()

            time.sleep(0.045)
            frame += 1

    finally:
        sys.stdout.write(SHOW_CURSOR)
        sys.stdout.flush()


def print_green(text: str = "", end: str = "\n") -> None:
    """Imprime texto en verde estilo Matrix."""
    print(f"{GREEN}{text}{RESET}", end=end)


def print_bright(text: str = "", end: str = "\n") -> None:
    """Imprime texto en verde brillante."""
    print(f"{BRIGHT_GREEN}{text}{RESET}", end=end)


def banner() -> None:
    """Banner de inicio estilo hacker."""
    logo = r"""
    ██████╗ ██╗  ██╗██╗███████╗██╗  ██╗██╗  ██╗██╗   ██╗███╗   ██╗████████╗███████╗██████╗ 
    ██╔══██╗██║  ██║██║██╔════╝██║  ██║██║  ██║██║   ██║████╗  ██║╚══██╔══╝██╔════╝██╔══██╗
    ██████╔╝███████║██║███████╗███████║███████║██║   ██║██╔██╗ ██║   ██║   █████╗  ██████╔╝
    ██╔═══╝ ██╔══██║██║╚════██║██╔══██║██╔══██║██║   ██║██║╚██╗██║   ██║   ██╔══╝  ██╔══██╗
    ██║     ██║  ██║██║███████║██║  ██║██║  ██║╚██████╔╝██║ ╚████║   ██║   ███████╗██║  ██║
    ╚═╝     ╚═╝  ╚═╝╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
                                    K M P   E S C A N E R
    """
    print(f"{BRIGHT_GREEN}{logo}{RESET}")
    print_green("=" * 70)
    print_bright("  [ SISTEMA INICIADO ]  Escáner de firmas phishing con algoritmo KMP")
    print_green("=" * 70)
    print()
