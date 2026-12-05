# logica.py: los cálculos y los textos de tu app.
# La app muestra lo que guardes en las variables de este archivo.
# No necesitas cambiar app.py.
# Solo ciclos, condicionales, listas y funciones.

from datos import cargar


# ==============================================================
# TU BASE DE DATOS
# ==============================================================
# Cambia el nombre por el del archivo CSV de tu base de datos.
# Los archivos están en la carpeta bases_de_datos.
# Para ver los nombres de las columnas, abre la app y, en Inicio,
# haz clic en "Ver una fila de la base de datos".

ARCHIVO = "visitas_tienda_en_linea.csv"

filas = cargar(ARCHIVO)


# ==============================================================
# TU APP
# ==============================================================

# El nombre de la app y una frase que diga para qué sirve. Por ejemplo:
#   nombre_app = "Vuelos de El Paso a Dallas"
#   descripcion_app = "Qué vuelo reservar para llegar a tiempo a una junta en Dallas."
nombre_app = "LineShop"
descripcion_app = "Análisis de tendencias de consumo y estrategias publicitarias."

# La persona para quien es la app: quién es y qué necesita decidir. Por ejemplo:
#   persona = "Mariana, ingeniera de procesos"
#   quien_es = "Trabaja en una maquiladora de Juárez y vuela seguido a Dallas para juntas."
#   decision = "Qué vuelo reservar para llegar a tiempo a la junta."
persona = "Roberto Enriquez"
quien_es = "Administrador de Marketing y tendencias de consumo. Debe de analizar compras y datos para la aplicación de estrategias."
decision = "Debemos aplicar estrategias de encanche y publicidad, o las actuales funcionan?"


# ==============================================================
# PREGUNTA 1
# ==============================================================

# Escribe tu pregunta. Por ejemplo: "¿Con qué aerolínea es más probable llegar a tiempo?"
pregunta_1 = "¿Estamos teniendo un aumento de clientes?"

# ---------- Funciones auxiliares ----------
# Si necesitas funciones que se usan en la respuesta o en la gráfica, escríbelas aquí,
# como en el logica.py de la app de ejemplo.
def obtener_porcentaje(parte, total):
    if total == 0:
        return 0.0
    return round((parte / total) * 100, 2)


def resumir_flujo_clientes(lista_filas):
    total_visitas = len(lista_filas)
    nuevos = 0
    recurrentes = 0
    salieron_antes_pago = 0
    compraron = 0

    for fila in lista_filas:
        tipo_visitante = fila["visitante"]
        carrito = fila["agrego_al_carrito"]
        inicio_pago = fila["inicio_pago"]
        compro = fila["compro"]

        if tipo_visitante == "Nuevo":
            nuevos = nuevos + 1
        elif tipo_visitante == "Recurrente":
            recurrentes = recurrentes + 1

        if carrito == "Sí" and inicio_pago == "No":
            salieron_antes_pago = salieron_antes_pago + 1

        if compro == "Sí":
            compraron = compraron + 1

    porc_nuevos = obtener_porcentaje(nuevos, total_visitas)
    porc_salieron_antes_pago = obtener_porcentaje(salieron_antes_pago, total_visitas)
    porc_compraron = obtener_porcentaje(compraron, total_visitas)

    return [nuevos, recurrentes, salieron_antes_pago, compraron, porc_nuevos, porc_salieron_antes_pago, porc_compraron]


# ---------- Respuesta ----------
# Escribe el cálculo dentro de esta función y regresa la respuesta.
# Puedes crear funciones auxiliares y llamarlas dentro de esta función.
def calcular_respuesta_1():
    datos = resumir_flujo_clientes(filas)
    porc_nuevos = datos[4]
    porc_salieron_antes_pago = datos[5]
    porc_compraron = datos[6]
    return (
        f"Flujo nuevo: {porc_nuevos}% | "
        f"Salieron antes del pago (con carrito): {porc_salieron_antes_pago}% | "
        f"Compraron: {porc_compraron}%"
    )

respuesta_1 = calcular_respuesta_1()

# ---------- Gráfica (opcional, puntos extra) ----------
# Si no vas a hacer la gráfica, deja la lista de opciones vacía: opciones_grafica_1 = []
# Una barra por cada opción que comparas. Por ejemplo, para comparar aerolíneas:
#   titulo_grafica_1 = "Porcentaje de vuelos que llegan a tiempo, por aerolínea"
#   opciones_grafica_1 = ["American", "Southwest"]
#   calcular_valores_grafica_1(opciones_grafica_1) regresa [76.3, 79.1]
titulo_grafica_1 = "Porcentaje del flujo de visitas según etapa"

# Las opciones que comparas: una barra por cada una.
opciones_grafica_1 = ["Visitantes nuevos", "Salieron antes del pago", "Llegaron a comprar"]

# Recibe las opciones y regresa la lista con el valor de cada una, en el mismo orden.
def calcular_valores_grafica_1(opciones):
    datos = resumir_flujo_clientes(filas)
    valores = []
    for opcion in opciones:
        if opcion == "Visitantes nuevos":
            valor = datos[4]
        elif opcion == "Salieron antes del pago":
            valor = datos[5]
        elif opcion == "Llegaron a comprar":
            valor = datos[6]
        else:
            valor = 0
        valores.append(valor)
    return valores

valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)

# ---------- Cómo se calculó ----------
# Un texto por paso, en orden. Por ejemplo:
#   "Se separaron los vuelos de El Paso a Dallas."
pasos_1 = [
    "Se recorrieron las filas para clasificar cada visita como visitante Nuevo o Recurrente.",
    "Se contaron las visitas que agregaron al carrito pero no iniciaron pago (salieron antes del pago) y las que concretaron compra.",
    "Se dividió cada conteo entre el total de visitas y se multiplicó por 100 para obtener los porcentajes.",
]


# ==============================================================
# PREGUNTA 2
# ==============================================================

# Igual que en la pregunta 1.
pregunta_2 = "¿Qué categorías reciben más atención?, ¿cuáles necesitan más difusión?"

# ---------- Funciones auxiliares ----------
def contar_categorias_vistas(lista_filas):
    categorias = []
    conteos = []

    for fila in lista_filas:
        cat = fila["categoria_mas_vista"]
        posicion = -1

        for i in range(len(categorias)):
            if categorias[i] == cat:
                posicion = i

        if posicion == -1:
            categorias.append(cat)
            conteos.append(1)
        else:
            conteos[posicion] = conteos[posicion] + 1

    return [categorias, conteos]


def obtener_extremos_categoria(categorias, conteos):
    cat_mayor = ""
    mayor = -1
    cat_menor = ""
    menor = -1

    for i in range(len(categorias)):
        if categorias[i] != "No vio productos":
            if mayor == -1 or conteos[i] > mayor:
                mayor = conteos[i]
                cat_mayor = categorias[i]
            if menor == -1 or conteos[i] < menor:
                menor = conteos[i]
                cat_menor = categorias[i]

    if mayor == -1:
        mayor = 0
    if menor == -1:
        menor = 0

    return [cat_mayor, mayor, cat_menor, menor]


def contar_coincidencia_y_carrito(lista_filas):
    coinciden = 0
    for fila in lista_filas:
        if (
            fila["compro"] == "Sí"
            and fila["agrego_al_carrito"] == "Sí"
            and fila["categoria_mas_vista"] == fila["categoria_comprada"]
        ):
            coinciden = coinciden + 1
    return coinciden

# ---------- Respuesta ----------
def calcular_respuesta_2():
    resumen = contar_categorias_vistas(filas)
    categorias = resumen[0]
    conteos = resumen[1]

    extremos = obtener_extremos_categoria(categorias, conteos)
    cat_mayor = extremos[0]
    mayor = extremos[1]
    cat_menor = extremos[2]
    menor = extremos[3]

    total_filas = len(filas)
    porc_mayor = obtener_porcentaje(mayor, total_filas)

    compras_menor = 0
    total_compras = 0
    for fila in filas:
        if fila["compro"] == "Sí":
            total_compras = total_compras + 1
            if fila["categoria_comprada"] == cat_menor:
                compras_menor = compras_menor + 1

    porc_compras_menor = obtener_porcentaje(compras_menor, total_compras)
    coinciden_carrito = contar_coincidencia_y_carrito(filas)

    return (
        f"Más vista: {cat_mayor} ({mayor} visitas, {porc_mayor}%) | "
        f"Menos vista: {cat_menor} ({menor} visitas, {porc_compras_menor}% de compras) | "
        f"Compra + carrito + categoría coincidente: {coinciden_carrito}"
    )

respuesta_2 = calcular_respuesta_2()

# ---------- Gráfica (opcional, puntos extra) ----------
titulo_grafica_2 = "Visitas por categoría"

resumen_grafica_2 = contar_categorias_vistas(filas)
opciones_grafica_2 = resumen_grafica_2[0]

def calcular_valores_grafica_2(opciones):
    resumen = contar_categorias_vistas(filas)
    cats = resumen[0]
    vals = resumen[1]
    valores = []

    for opcion in opciones:
        valor = 0
        for i in range(len(cats)):
            if cats[i] == opcion:
                valor = vals[i]
        valores.append(valor)

    return valores

valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)

# ---------- Cómo se calculó ----------
pasos_2 = [
    "Se recorrieron las filas para registrar cada categoría vista y acumular su conteo en listas paralelas.",
    "Se compararon los conteos con mayor y menor para encontrar la categoría más vista y la menos vista.",
    "Se calcularon los porcentajes correspondientes y se contaron las compras con carrito donde coincide categoria_mas_vista y categoria_comprada.",
]

# ==============================================================
# PREGUNTA 3
# ==============================================================

# Igual que en la pregunta 1.
pregunta_3 = "¿Funciona bien nuestra tienda en línea? Visto financieramente."

# ---------- Funciones auxiliares ----------
def leer_numero(valor):
    if valor == "" or valor is None:
        return 0.0
    numero = float(valor)
    if numero != numero:
        return 0.0
    return numero
def calcular_finanzas(lista_filas):
    total_visitas = len(lista_filas)
    suma_numero_visita = 0
    total_compras = 0
    total_articulos = 0.0
    monto_total = 0.0

    for fila in lista_filas:
        suma_numero_visita = suma_numero_visita + int(leer_numero(fila["numero_visita"]))
        articulos = leer_numero(fila["articulos_comprados"])
        monto = leer_numero(fila["monto_usd"])

        total_articulos = total_articulos + articulos
        monto_total = monto_total + monto

        if fila["compro"] == "Sí":
            total_compras = total_compras + 1

    if total_compras == 0:
        promedio_compra = 0.0
    else:
        promedio_compra = monto_total / total_compras

    return [
        total_visitas,
        suma_numero_visita,
        total_compras,
        int(total_articulos),
        round(monto_total, 2),
        round(promedio_compra, 2),
    ]



# ---------- Respuesta ----------
def calcular_respuesta_3():
    datos = calcular_finanzas(filas)
    visitas = datos[0]
    compras = datos[2]
    articulos = datos[3]
    monto = datos[4]
    promedio = datos[5]
    conversion = obtener_porcentaje(compras, visitas)

    return (
        f"{visitas} visitas, {compras} compras ({conversion}% conversión), "
        f"{articulos} artículos, ${monto} USD totales y ${promedio} USD promedio por compra"
    )

respuesta_3 = calcular_respuesta_3()

# ---------- Gráfica (opcional, puntos extra) ----------
titulo_grafica_3 = "Resumen financiero y de actividad de la tienda"

opciones_grafica_3 = ["Compras totales", "Artículos comprados", "Promedio compra (USD)"]

def calcular_valores_grafica_3(opciones):
    datos = calcular_finanzas(filas)
    valores = []
    for opcion in opciones:
        if opcion == "Compras totales":
            valor = datos[2]
        elif opcion == "Artículos comprados":
            valor = datos[3]
        elif opcion == "Promedio compra (USD)":
            valor = datos[5]
        else:
            valor = 0
        valores.append(valor)
    return valores

valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)

# ---------- Cómo se calculó ----------
pasos_3 = [
    "Se sumaron las visitas registradas, las compras exitosas (compro == 'Sí'), los artículos comprados y el monto en USD de los 3 meses (noviembre 2020 a enero 2021).",
    "Se calculó el porcentaje de visitas que terminaron en compra.",
    "Se dividió el monto total en USD entre el total de compras para obtener el promedio por compra.",
]
