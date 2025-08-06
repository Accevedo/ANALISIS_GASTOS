# 📊 Análisis y Visualización de Gastos Personales

Este proyecto consiste en la carga, análisis y visualización de datos reales o simulados de gastos personales durante el mes. El objetivo es entender mejor cómo, cuándo y en qué categorías se gasta el dinero, utilizando `pandas` y `matplotlib` para el análisis y la visualización.

---

## 🛠️ Tecnologías utilizadas

- Python 3.11+
- pandas
- matplotlib
- tabulate (para imprimir en consola de forma tabular)
- Jupyter Notebook (opcional para visualización interactiva)

---

## 📁 Estructura del proyecto


Basándonos en la imagen de tu estructura de archivos, aquí tienes una propuesta de README.md con un formato claro y explicativo.

Markdown

# 📊 ANÁLISIS DE GASTOS

Este proyecto tiene como objetivo principal realizar un análisis de datos de gastos, utilizando una estructura de directorios organizada y modular.

---

### 📂 Estructura del Proyecto

---

### 🚀 Uso

1.  **Instalar dependencias:**
    * Activar el entorno virtual: `source env/Scripts/activate`
    * Instalar las librerías necesarias (usualmente desde un `requirements.txt`).

2.  **Ejecutar el proyecto:**
    * Desde la terminal, ejecutar el archivo principal: `python main.py`

---

### ⚙️ Notas Adicionales

* La carpeta `config` contiene archivos de configuración y variables importantes.
* La lógica del programa está separada en el directorio `core`.
* Los datos se almacenan en el directorio `data`.
* El entorno virtual (`env/`) se utiliza para aislar las dependencias del proyecto.

ANALISIS_GASTOS/
├── config/
│   ├── pycache/         # Caché de Python (ignorada)
│   ├── globals.py           # Variables globales del proyecto
│   └── pyvenv.cfg           # Archivo de configuración del entorno virtual (ignorada)
│
├── core/
│   ├── pycache/         # Caché de Python (ignorada)
│   ├── init.py          # Indica que 'core' es un paquete de Python
│   ├── analisis.py          # Lógica principal del análisis de datos
│   └── visualizacion.py     # Lógica para la creación de gráficos y visualizaciones
│
├── data/
│   ├── gastos_ficticios.csv # Datos de prueba o ejemplo
│   └── gastos.csv           # Conjunto de datos principal
│
├── env/                     # Entorno virtual de Python (ignorada)
│   ├── Include/
│   ├── Lib/
│   ├── Scripts/
│   └── share/
│
├── .gitignore               # Archivo para ignorar 'env/', 'pycache/' y otros archivos
├── main.py                  # Punto de entrada principal para ejecutar el proyecto
└── README.md                # Descripción del proyecto

---

## 📌 Funcionalidades principales

### 🔍 Análisis de datos (`analisis.py`)
- Carga segura y parseada del archivo CSV.
- Agrupación de gastos por:
  - Categoría (`monto_por_categoria`)
  - Día de la semana (`gasto_por_dia`)
  - Fecha completa (`gasto_por_fecha`)
- Cálculo del top 5 gastos más altos (`top5_gastos`)
- Cálculo del gasto promedio diario (`promedio_gasto_diario`)
- 

---

### 📈 Visualización de datos (`visualizacion.py`)
- **Gráfico de pastel**: Distribución porcentual de gastos por categoría
- **Gráfico de barras**: Comparación de gastos por día de la semana
- **Gráfico de línea acumulada**: Evolución del gasto durante el mes (cumulative line chart)
- Personalización visual:
  - Marcadores por punto (`marker='o'`)
  - Anotaciones sobre valores altos
  - Grid para lectura más clara

---

## 📂 Dataset de ejemplo (`gastos.csv`)

El archivo de gastos debe tener las siguientes columnas:

| fecha       | categoria       | monto | descripcion         |
|-------------|------------------|-------|----------------------|
| 2025-08-01  | comida           | 795   | Taco Bell           |
| 2025-08-02  | transporte       | 1000  | Gasolina            |
| ...         | ...              | ...   | ...                 |

La fecha debe estar en formato `YYYY-MM-DD`.  
El monto debe estar en números enteros o flotantes.

---

## ▶️ Cómo ejecutar el proyecto

1. Clona el repositorio:
   ```bash
   git clone https://github.com/tu_usuario/proyecto_analisis_gastos.git
   cd proyecto_analisis_gastos
