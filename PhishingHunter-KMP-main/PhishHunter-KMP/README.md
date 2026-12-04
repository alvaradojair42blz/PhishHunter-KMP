# PhishHunter-KMP

Escáner de firmas para el análisis de archivos locales y contenido web utilizando el algoritmo **Knuth-Morris-Pratt (KMP)** en Python.

## Características
- **Motor de búsqueda KMP (`src/algoritm_kmp.py`)**: Cálculo de la tabla LPS (`construir_tabla_lps`) y búsqueda lineal (`buscar_kmp`) evitando retrocesos innecesarios sobre el texto analizado.
- **Gestión de entrada y salida (`src/utils.py`)**: Carga de firmas (`cargar_firmas`), lectura de archivos locales (`cargar_archivo_sospechoso` / `cargar_lineas_archivo`) y descarga controlada de URLs remotas (`cargar_url_remota`) con `User-Agent`, `timeout` y límite de tamaño.
- **Orquestador CLI (`main.py`)**: Menú interactivo para analizar URLs remotas o archivos locales y generar un reporte de coincidencias con sus posiciones exactas.
- **Pruebas unitarias (`tests/test_kmp.py`)**: Suite con `unittest` que valida la tabla LPS, coincidencias únicas, múltiples, traslapadas y casos límite.

## Estructura del proyecto

```text
PhishHunter-KMP/
├── data/
│   └── firmas.txt
├── src/
│   ├── algoritm_kmp.py
│   └── utils.py
├── tests/
│   ├── test_kmp.py
│   └── test_muestra.html
├── main.py
├── requirements.txt
└── README.md
```

## INSTALAR DEPENDENCIAS
pip install -r requirements.txt

## EJECUTAR ESCANER
py main.py

## EJECUTAR PRUEBAS UNITARIAS
py -m unittest discover -s tests