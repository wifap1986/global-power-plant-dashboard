Global Power Plant Dashboard

Dashboard interactivo desarrollado con Python y Streamlit para comunicar los principales resultados obtenidos durante el análisis exploratorio de datos de la Global Power Plant Database.

Descripción del proyecto

Este proyecto presenta de forma interactiva información relacionada con centrales eléctricas ubicadas en diferentes países. El análisis considera variables como la fuente primaria de energía, la capacidad instalada y la generación eléctrica estimada.

El dashboard fue construido a partir del análisis exploratorio realizado previamente y tiene como objetivo presentar los resultados de manera sencilla para usuarios no especializados en análisis de datos.

La aplicación permite aplicar filtros por fuente primaria de energía y capacidad instalada, consultar indicadores principales, explorar los registros del dataset y visualizar patrones mediante gráficos interactivos.

Dataset

El proyecto utiliza la Global Power Plant Database, un conjunto de datos que contiene información sobre plantas de generación eléctrica en diferentes países.

Entre las principales variables utilizadas se encuentran:

country: país donde se encuentra la planta.

name: nombre de la central eléctrica.

fuel1: fuente primaria de energía.

capacity_mw: capacidad instalada en megavatios.

estimated_generation_gwh: generación eléctrica estimada en GWh.

Dashboard publicado

El dashboard está disponible en Streamlit Community Cloud:

URL:
https://global-power-plant-dashboard-j7ase665a7g8biymsxptku.streamlit.app/  

Captura del dashboard

<img width="1837" height="916" alt="image" src="https://github.com/user-attachments/assets/ee588d76-6154-43e4-a91a-3273a7e18978" />


Funcionalidades principales

El dashboard incluye:

Filtro interactivo por fuente primaria de energía.

Filtro por rango de capacidad instalada.

Visualización del número de plantas seleccionadas.

Cálculo de capacidad media.

Cálculo de desviación estándar.

Cálculo de capacidad instalada total.

Tabla interactiva con los registros filtrados.

Gráfico del número de plantas por fuente de energía.

Boxplot de la distribución de capacidad instalada.

Gráfico de dispersión entre capacidad instalada y generación estimada.

Comparación estadística entre centrales de carbón y gas.

Sección de hallazgos explicada en lenguaje no técnico.

Principales hallazgos

Las plantas presentan grandes diferencias en su capacidad instalada según la tecnología utilizada.

Las centrales nucleares, de carbón y de gas tienden a presentar capacidades promedio superiores a tecnologías como solar, biomasa y residuos.

Se observa una relación positiva entre la capacidad instalada y la generación eléctrica estimada.

La variable capacity_mw presenta una alta dispersión y valores extremos asociados con grandes centrales eléctricas.

La importancia de una fuente energética no debe evaluarse únicamente por el número de plantas, sino también por su capacidad instalada y generación eléctrica.

Validación estadística

Se comparó la capacidad instalada de las centrales que utilizan carbón con las centrales que utilizan gas mediante una prueba t de Welch.

Los resultados mostraron que las plantas de carbón presentan una capacidad promedio superior a las plantas de gas y que la diferencia observada es estadísticamente significativa.

Instalación y ejecución local

1. Clonar el repositorio

git clone https://github.com/wifap1986/global-power-plant-dashboard.git

2. Ingresar a la carpeta del proyecto

cd global-power-plant-dashboard

3. Instalar las dependencias

pip install -r requirements.txt

4. Ejecutar Streamlit

python -m streamlit run app.py

La aplicación se abrirá normalmente en:

http://localhost:8501

Tecnologías utilizadas

Python

Streamlit

Pandas

Matplotlib

Seaborn

SciPy

Git

GitHub

Autor

Wilson Fernando Ariza Pineda

Curso: Programación para el análisis de datos
Código: 203008069
Universidad Nacional Abierta y a Distancia - UNAD
2026
