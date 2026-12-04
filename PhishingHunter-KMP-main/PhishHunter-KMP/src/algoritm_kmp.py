'''QUE HACE ESTA FUNCION?

Calcula la tabla LPS (Longest Proper Suffix which is also Prefix) para un patrón dado.
'''
def construir_tabla_lps(patron: str) -> list[int]:
    if not patron:
        return []

    lps = [0] * len(patron)
    longitud = 0
    i = 1

    while i < len(patron):
        if patron[i] == patron[longitud]:
            longitud += 1
            lps[i] = longitud
            i += 1
        else:
            if longitud != 0:
                longitud = lps[longitud - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


'''
QUE HACE ESTA FUNCION?

Busca todas las ocurrencias del patrón en el texto utilizando el algoritmo KMP.
'''
def buscar_kmp(texto: str, patron: str) -> list[int]:
    if not texto or not patron or len(patron) > len(texto):
        return []

    lps = construir_tabla_lps(patron)
    i = 0 
    j = 0  
    coincidencias: list[int] = []

    while i < len(texto):
        if texto[i] == patron[j]:
            i += 1
            j += 1

        if j == len(patron):
            coincidencias.append(i - j)
            j = lps[j - 1]
        elif i < len(texto) and texto[i] != patron[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return coincidencias