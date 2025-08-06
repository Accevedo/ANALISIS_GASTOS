import matplotlib.pyplot as plt 
from core.analisis import monto_por_categoria, gasto_por_dia, top5_gastos, gastos_dias_completos

# Visualiza la distribución de gastos por categoría usando un gráfico de pastel
def visualizar_monto_categoria():
    datos = monto_por_categoria()  # Obtiene los datos de monto por categoría
    datos.plot.pie(
        autopct='%1.1f%%',   # Muestra el porcentaje con 1 decimal
        figsize=(6, 6),       # Define el tamaño de la figura
        startangle=90,        # Comienza el gráfico desde arriba
        shadow=True           # Agrega sombra para estilo
    )
    plt.title("Distribución de Gastos")  # Título del gráfico
    plt.ylabel("")  # Oculta la etiqueta del eje Y
    plt.show()      # Muestra el gráfico

# Visualiza el gasto por día de la semana usando un gráfico de barras
def visualiza_gasto_por_dia():
    datos = gasto_por_dia()  # Obtiene los datos de gasto por día
    datos.plot(kind='bar', figsize=(5, 5), title="Gasto por dias de semana")  # Gráfico de barras
    plt.xlabel("Dias de la semana")  # Etiqueta del eje X
    plt.xticks(rotation=45)          # Rota las etiquetas del eje X
    plt.ylabel("Monto gastado")      # Etiqueta del eje Y
    plt.show()                       # Muestra el gráfico

# Visualiza los 5 mayores gastos por descripción usando un gráfico de pastel
def visualizar_monto_descripcion():
    datos = top5_gastos()  # Obtiene los 5 mayores gastos
    datos.set_index('descripcion')['monto'].plot.pie(
        autopct = '%1.1f%%',   # Muestra el porcentaje con 1 decimal
        figsize=(6, 6),        # Define el tamaño de la figura
        startangle=90,         # Comienza el gráfico desde arriba
        shadow=True            # Agrega sombra para estilo
    )
    plt.title("descripcion de gastos")  # Título del gráfico
    plt.ylabel("")                     # Oculta la etiqueta del eje Y
    plt.show()                         # Muestra el gráfico

# Visualiza la línea de tiempo de los gastos acumulados
def liena_de_tiempo():
    datos = gastos_dias_completos()  # Obtiene los datos de gastos por día
    datos.plot(
        kind='line', 
        figsize=(10,8),
        title="Gastos acumulados en el tiempo", 
        marker='o',
        linewidth=2, 
        color='tab:blue'
    )
    plt.xlabel("Fechas")               # Etiqueta del eje X
    plt.xticks(rotation=45)            # Rota las etiquetas del eje X
    plt.ylabel("Montos acumulativos")  # Etiqueta del eje Y
    plt.grid(True)                     # Muestra la cuadrícula
    plt.legend()                       # Muestra la leyenda
    plt.show()                         # Muestra el gráfico
