# Dataset original
ventas_crudas = [
    " 1001 | Laptop Pro 15 | Electronica | 1250.00 | 1 ",
    "1002|mouse inalambrico|ELECTRONICA|-25.50|2",
    "1003|Teclado Mecanico|accesorios|85.00|0",
    "1004|Monitor 27 pulgadas|Electronica|None|1",
    "1005|Silla Ergonomica|Muebles|310.00|2",
    "1006| mouse INALAMBRICO |electronica|25.50|3",
    "1007|Webcam HD|Accesorios|45.00|-1",
    "1008|Escritorio Elevable|MUEBLES|450.00|1",
    "1009|Hub USB-C|Accesorios||4",
    "1010|Laptop Pro 15|Electronica|1250.00|2",
    "1011|auriculares bluetooth|ACCESORIOS|60.00|2"
]

# 1. Variables para contar y acumular
validos = 0
descartados = 0
ingreso_total = 0.0
ventas_por_producto = {}

# 2. Procesar cada fila con un bucle for
for linea in ventas_crudas:
    partes = linea.split("|")
    
    # Extraer el nombre del producto limpiando espacios y normalizando mayúsculas
    producto = partes[1].strip().title()
    
    # NOTA: Guardar precio y cantidad primero como _txt para comprobar valores ("") o "None" antes de convertirlos a número,evitando así un ValueError.
    precio_txt = partes[3].strip()
    cant_txt = partes[4].strip()
    
    # Comprobar si falta el precio antes de realizar la conversión
    if precio_txt == "" or precio_txt == "None":
        descartados = descartados + 1
    else:
        # Una vez validado que es un texto seguro, convertir a númerosa (sin _txt)
        # para poder realizar operaciones matemáticas y comparaciones numéricas.
        precio = float(precio_txt)
        cant = int(cant_txt)
        
        # Comprobar si los valores numéricos son incorrectos (negativos o cantidad 0)
        if precio < 0 or cant <= 0:
            descartados = descartados + 1
        else:
            # Dato correcto: sumamos al total e incrementamos contadores
            validos = validos + 1
            subtotal = precio * cant
            ingreso_total = ingreso_total + subtotal
            
            # Acumular el ingreso total generado por cada producto
            if producto in ventas_por_producto:
                ventas_por_producto[producto] = ventas_por_producto[producto] + subtotal
            else:
                ventas_por_producto[producto] = subtotal

# 3. Calculamos el ticket promedio (media) al finalizar el bucle
ticket_promedio = ingreso_total / validos

# 4. Buscar el producto más rentable (máximo)

    # Crear variable vacía y con valor 0.0 para guardar el nombre y el ingreso más alto encontrado hasta el momento
mas_rentable = ""
max_ingreso = 0.0

    # Recorrer cada producto (clave) dentro del diccionario 'ventas_por_producto'
for prod in ventas_por_producto:
    
    # Comparar si el dinero generado por el producto actual supera el récord actual ('max_ingreso')
    if ventas_por_producto[prod] > max_ingreso:
        
        # Si es mayor, actualizar el récord con este nuevo valor
        max_ingreso = ventas_por_producto[prod]
        
        # Y guardar el nombre de este producto como el nuevo más rentable
        mas_rentable = prod

# 5. Mostrar resultados por pantalla
print("Registros válidos:", validos)
print("Registros descartados:", descartados)
print("Ingreso total:", round(ingreso_total, 2), "€")
print("Ticket promedio:", round(ticket_promedio, 2), "€")
print("Producto más rentable:", mas_rentable, "(", round(max_ingreso, 2), "€ )")