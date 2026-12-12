# AHT Agrology Field Automation
**Automatic decoding of land-unit symbols into geodatabase attribute codes (ArcGIS / Python)**

**Decodificación automática de símbolos de unidades de tierra en códigos de atributos de una geodatabase (ArcGIS / Python)**

---

## English

### Overview
Soil and land-capability surveys label each *Homogeneous Land Area* (Área Homogénea de Tierra, AHT) polygon with a compact alphanumeric **symbol** that encodes many properties at once: land class, climate, slope, water and wind erosion, mass movement, flooding, waterlogging, drainage, water table, effective depth, dense horizons, coarse fragments, stoniness, rockiness, sodicity, salinity, gypsum, acidity, miscellaneous land types and potential value.

Filling those attributes by hand for every polygon is slow and error-prone. This ArcGIS script tool reads the `SIMBOLO` field, decodes it automatically against the coded-value domains of the geodatabase, and writes a new feature class with all attribute fields filled in, plus area in hectares and the processing year.

### How it works
1. Domains are read from the geodatabase and turned into one lookup table per attribute.
2. The symbol is cleaned (spaces and quotes removed) and read **left to right**.
3. For each attribute, a short window of characters is taken from the current position and the **longest prefix** found in that attribute's lookup table is consumed. If nothing matches, the attribute is set to `0` and the position does not move.
4. Special rules: `ZU` is read as `TA`; some miscellaneous land types (`MR`, `ME`, `ZM`, `FM`) cannot have a slope class, so slope is set to `0` and removed from the symbol.
5. Area (hectares, planar) and year are added, and the row is written to `AREA_HOMOGENEA_TIERRA_filled`.

### Repository structure
```
├── src/
│   └── Automatizacion_AHT_Agrologia.py   # ArcGIS script tool
├── .gitignore
└── README.md
```

### Requirements and usage
- ArcGIS Pro or ArcGIS Desktop 10.x (provides `arcpy`).
- A file geodatabase containing the `AREA_HOMOGENEA_TIERRA` feature class, an `AHT` feature dataset, and the expected coded-value domains (their names are listed in the script, in the section `#Dominios a cambiar`).
- Add `src/Automatizacion_AHT_Agrologia.py` as a script tool in a toolbox with two parameters: (0) geodatabase, (1) feature class (must be inside that geodatabase). Run it from ArcGIS.
- Output: `AHT/AREA_HOMOGENEA_TIERRA_filled`, with the same number of records as the input.

### Data availability
The geodatabases are **not included**: they are restricted-use and/or very large. The expected inputs are documented above and in the domain names listed in the script.

### Notes
- Developed for the IGAC's Agrology Subdirectorate workflow.
- Author: *Juan José Toro Yepes* · Contact: *juantoro31296@gmail.com*

---

## Español

### Descripción general
En los estudios de suelos y de capacidad de uso, cada polígono de *Área Homogénea de Tierra* (AHT) se identifica con un **símbolo** alfanumérico compacto que codifica muchas propiedades a la vez: clase de tierra, clima, pendiente, erosión hídrica y eólica, remoción en masa, inundación, encharcamiento, drenaje, nivel freático, profundidad efectiva, horizontes dénsicos, fragmentos gruesos, pedregosidad, rocosidad, sodicidad, salinidad, yeso, acidez, misceláneos y valor potencial.

Diligenciar esos atributos a mano para cada polígono es lento y propenso a errores. Esta herramienta de ArcGIS lee el campo `SIMBOLO`, lo decodifica automáticamente con los dominios de la geodatabase y escribe una nueva clase de entidad con todos los campos diligenciados, además del área en hectáreas y el año de procesamiento.

### Cómo funciona
1. Se leen los dominios de la geodatabase y se convierten en una tabla de consulta por atributo.
2. Se limpia el símbolo (sin espacios ni comillas) y se lee **de izquierda a derecha**.
3. Para cada atributo se toma una ventana corta de caracteres desde la posición actual y se consume el **prefijo más largo** que exista en su tabla. Si no hay coincidencia, el atributo queda en `0` y la posición no avanza.
4. Reglas especiales: `ZU` se lee como `TA`; algunos misceláneos (`MR`, `ME`, `ZM`, `FM`) no llevan pendiente, por lo que la pendiente se pone en `0` y se elimina del símbolo.
5. Se agregan el área (hectáreas, planar) y el año, y el registro se escribe en `AREA_HOMOGENEA_TIERRA_filled`.

### Estructura del repositorio
```
├── src/
│   └── Automatizacion_AHT_Agrologia.py   # herramienta de script de ArcGIS
├── .gitignore
└── README.md
```

### Requisitos y uso
- ArcGIS Pro o ArcGIS Desktop 10.x (incluye `arcpy`).
- Una GDB de archivos con la clase de entidad `AREA_HOMOGENEA_TIERRA`, un dataset `AHT` y los dominios esperados (sus nombres están en el script, en la sección `#Dominios a cambiar`).
- Agregar `src/Automatizacion_AHT_Agrologia.py` como herramienta de script en una toolbox con dos parámetros: (0) geodatabase, (1) clase de entidad (debe estar dentro de esa GDB). Ejecutarla desde ArcGIS.
- Resultado: `AHT/AREA_HOMOGENEA_TIERRA_filled`, con el mismo número de registros que la entrada.

### Disponibilidad de datos
Las geodatabases **no se incluyen**: son de uso restringido y/o muy pesadas. Las entradas esperadas están descritas arriba y en los nombres de dominio indicados en el script.

### Notas
- Desarrollada para el flujo de trabajo de la Subdirección de Agrología del IGAC.
- Autor: *Juan José Toro Yepes* · Contacto: *juantoro31296@gmail.com*
