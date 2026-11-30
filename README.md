# 1.Mini-Pipeline-ETL-de-Ventas-E-commerce

## Flujo de trabajo
Requisitos lógicos (qué pide el problema) ➡️ Flowchart (diseño visual de la lógica) ➡️ Comentarios en el código (dividir en micropasos tipo FCC) ➡️ Escribir código ➡️ Consulta puntual a la IA (solo para dudas de sintaxis o bloqueos)

## ¿Qué es este proyecto?

Este proyecto es una práctica de **procesamiento y limpieza de datos (ETL: Extract, Transform, Load)** desarrollada en Python puro. 

En un entorno real de e-commerce, las bases de datos suelen recibir registros con errores de captura (valores nulos, espacios no deseados, precios negativos o cantidades erróneas). El objetivo de este programa es transformar una lista de ventas en bruto llena de errores en un **reporte de ingresos limpio y fiable**.


## ¿Qué hace el código paso a paso?

Este script procesa los datos en 3 grandes etapas:

### 1. Extracción y Limpieza (`Extract & Transform`)
- **Separación de campos**: Toma cada cadena de texto y la divide por el delimitador `|` mediante el método `.split("|")`.
- **Eliminación de espacios**: Usa `.strip()` para quitar espacios en blanco al principio y al final de cada dato.
- **Normalización**: Utiliza `.title()` en los nombres de los productos para unificar variantes (por ejemplo, convierte `"mouse inalambrico"` y `" mouse INALAMBRICO "` en `"Mouse Inalambrico"`).

### 2. Validación de Calidad (`Validation`)
Antes de convertir las cadenas a números, el programa realiza controles de seguridad:
- **Variables de texto (`_txt`)**: Mantiene `precio_txt` y `cant_txt` como cadenas para comprobar si están vacías (`""`) o contienen `"None"`. Si intentáramos convertir un texto vacío directamente con `float()`, el programa fallaría (`ValueError`).
- **Filtrado de errores**: Descarta los registros que tienen precios vacíos/nulos, precios negativos (`precio < 0`) o cantidades menores o iguales a cero (`cant <= 0`), e incrementa el contador de `descartados`.

### 3. Carga y Cálculo de Indicadores (`Load & Report`)
Con los datos que superan los filtros de calidad:
- Incrementa el contador de `validos`.
- Calcula el subtotal (`precio * cantidad`) y lo acumula en `ingreso_total`.
- Acumula las ventas de cada producto en el diccionario `ventas_por_producto`.
- Al finalizar el bucle, calcula el **ticket promedio** (`ingreso_total / validos`) y determina el **producto más rentable**.


## 🔀 Diagrama del Flujo Lógico (Mapa del Código)

```mermaid
flowchart TD
    A[Inicio: Dataset ventas_crudas] --> B[Inicializar variables y contadores]
    B --> C[Bucle: Recorrer cada línea de texto]
    C --> D["Separar por '|' y limpiar espacios con strip"]
    D --> E{¿Precio está vacío o es 'None'?}
    E -- Sí --> F[descartados = descartados + 1]
    E -- No --> G[Convertir a float e int]
    G --> H{¿precio < 0 O cantidad <= 0?}
    H -- Sí --> F
    H -- No --> I[validos = validos + 1]
    I --> J[subtotal = precio * cantidad]
    J --> K[ingreso_total = ingreso_total + subtotal]
    K --> L[Acumular subtotal en ventas_por_producto]
    F --> M{¿Quedan más líneas?}
    L --> M
    M -- Sí --> C
    M -- No --> N[ticket_promedio = ingreso_total / validos]
    N --> O[Buscar producto más rentable en el diccionario]
    O --> P[Imprimir Reporte Final]
```
