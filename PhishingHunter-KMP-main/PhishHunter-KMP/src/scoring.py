'''QUE HACE ESTA FUNCION?
    Calcula un porcentaje heurístico de coincidencia de indicadores y su nivel.'''

def calcular_porcentaje_phishing(
    coincidencias_por_firma: dict[str, list[int]],
    total_firmas: int,
) -> tuple[float, str]:
    if not coincidencias_por_firma or total_firmas <= 0:
        return 0.0, "Bajo"

    firmas_detectadas = len(coincidencias_por_firma)
    total_ocurrencias = sum(len(posiciones) for posiciones in coincidencias_por_firma.values())
    ocurrencias_extra = max(0, total_ocurrencias - firmas_detectadas)

    # Hasta 80% por variedad de firmas distintas y hasta 20% por repeticiones extra
    aporte_variedad = (firmas_detectadas / total_firmas) * 80.0
    aporte_repeticiones = min(ocurrencias_extra * 4.0, 20.0)

    porcentaje = min(100.0, round(aporte_variedad + aporte_repeticiones, 1))

    if porcentaje >= 60.0:
        nivel = "Alto"
    elif porcentaje >= 25.0:
        nivel = "Moderado"
    else:
        nivel = "Bajo"

    return porcentaje, nivel