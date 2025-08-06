import pandas as pd
from config.globals import file

# Función para cargar los datos desde un archivo CSV
def cargar_datos():
    # Lee el archivo CSV y convierte la columna 'fecha' a tipo datetime
    df_gastos =  pd.read_csv(file, parse_dates=['fecha'])
    return df_gastos

# Función para obtener el monto total gastado por cada categoría
def monto_por_categoria():
    df = cargar_datos()
    # Agrupa por 'categoria' y suma los montos, ordenando de mayor a menor
    groupby_categoria = df.groupby('categoria')['monto'].sum().sort_values(ascending=False)
    return groupby_categoria

# Función para obtener el gasto total por día de la semana
def gasto_por_dia():
    df = cargar_datos()
    # Extrae el nombre del día de la columna 'fecha'
    df['dia'] = df['fecha'].dt.day_name()
    # Agrupa por 'dia' y suma los montos, ordenando de mayor a menor
    agrupar_dias = df.groupby('dia')['monto'].sum().sort_values(ascending=False)
    return agrupar_dias

# Función para obtener los 5 gastos más altos
def top5_gastos():
    df = cargar_datos()
    # Selecciona las 5 filas con mayor monto y muestra ciertas columnas
    pp =  df.nlargest(5, 'monto')[['descripcion', 'monto', 'fecha']]
    return pp

# Función para calcular el promedio de gasto por categoría
def promedio_por_dia():
    df = cargar_datos()
    # Agrupa por 'categoria' y suma los montos, luego calcula el promedio
    groupby_categoria = df.groupby('categoria')['monto'].sum()
    return groupby_categoria.mean()

# Función para obtener el monto acumulado de gastos ordenado por fecha
def gastos_dias_completos():
    df = cargar_datos()
    # Ordena el DataFrame por fecha
    ordenado_fecha = df.sort_values(by='fecha')
    # Calcula el monto acumulado
    ordenado_fecha['monto_acumulado'] = ordenado_fecha['monto'].cumsum()
    # Selecciona las columnas de interés y establece 'fecha' como índice
    mostrar_monto_ordenado_por_fechas = ordenado_fecha.loc[:, ['fecha', 'monto_acumulado']]
    return mostrar_monto_ordenado_por_fechas.set_index(['fecha'])
