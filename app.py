import streamlit as st
import pandas as pd
from scipy.stats import ttest_ind

st.set_page_config(
    page_title="Global Power Plant Dashboard",
    layout="wide"
)

# -----------------------------
# PORTADA
# -----------------------------

st.title("⚡ Global Power Plant Database")

st.subheader(
    "Análisis interactivo de capacidad y generación eléctrica mundial"
)

st.markdown(
    """
    **Programación para el Análisis de Datos**  
    **Universidad Nacional Abierta y a Distancia - UNAD**  
    **Estudiante:** Wilson Fernando Ariza Pineda  
    2026

    Este dashboard presenta los principales resultados del análisis
    exploratorio de la **Global Power Plant Database**. La aplicación permite
    explorar la distribución de las plantas eléctricas según el país, la fuente
    primaria de energía y la capacidad instalada, así como analizar su relación
    con la generación eléctrica estimada.

    Utilice los filtros del panel lateral para explorar dinámicamente los datos.
    """
)

st.divider()
# Cargar datos
df = pd.read_csv("global_power_plant_database.csv")

# -----------------------------
# SIDEBAR
# -----------------------------

st.sidebar.header("Filtros")

# Filtro por país
paises = sorted(df["country_long"].dropna().unique())

pais_seleccionado = st.sidebar.selectbox(
    "Selecciona un país:",
    options=["Todos"] + paises
)

# Crear un dataset temporal según el país seleccionado
if pais_seleccionado != "Todos":
    df_pais = df[df["country_long"] == pais_seleccionado].copy()
else:
    df_pais = df.copy()

# Filtro por fuente de energía
fuentes = sorted(df_pais["fuel1"].dropna().unique())

fuentes_seleccionadas = st.sidebar.multiselect(
    "Selecciona la fuente de energía:",
    options=fuentes,
    default=fuentes
)

# Filtro por capacidad instalada
capacidad_min = float(df_pais["capacity_mw"].min())
capacidad_max = float(df_pais["capacity_mw"].max())

rango_capacidad = st.sidebar.slider(
    "Rango de capacidad instalada (MW):",
    min_value=capacidad_min,
    max_value=capacidad_max,
    value=(capacidad_min, capacidad_max)
)


# -----------------------------
# APLICAR FILTROS
# -----------------------------

df_filtrado = df_pais[
    (df_pais["fuel1"].isin(fuentes_seleccionadas)) &
    (df_pais["capacity_mw"] >= rango_capacidad[0]) &
    (df_pais["capacity_mw"] <= rango_capacidad[1])
]

# -----------------------------
# MÉTRICAS PRINCIPALES
# -----------------------------

st.subheader("Indicadores principales")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Número de plantas",
    f"{len(df_filtrado):,}"
)

col2.metric(
    "Capacidad media",
    f"{df_filtrado['capacity_mw'].mean():,.2f} MW"
)

col3.metric(
    "Desviación estándar",
    f"{df_filtrado['capacity_mw'].std():,.2f} MW"
)

col4.metric(
    "Capacidad total",
    f"{df_filtrado['capacity_mw'].sum():,.2f} MW"
)

# -----------------------------
# MOSTRAR RESULTADOS
# -----------------------------

st.subheader("Datos filtrados")

st.write(
    "Número de registros:",
    len(df_filtrado)
)

st.dataframe(
    df_filtrado[
        [
            "country",
            "name",
            "fuel1",
            "capacity_mw",
            "estimated_generation_gwh"
        ]
    ],
    width="stretch"
)
import streamlit as st
import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# VISUALIZACIONES
# -----------------------------

st.subheader("Visualizaciones")

st.write("Número de plantas por fuente primaria de energía")

conteo_fuentes = (
    df_filtrado["fuel1"]
    .value_counts()
    .reset_index()
)

conteo_fuentes.columns = ["Fuente", "Número de plantas"]

fig1, ax1 = plt.subplots(figsize=(10, 5))

sns.barplot(
    data=conteo_fuentes,
    x="Fuente",
    y="Número de plantas",
    ax=ax1
)

ax1.set_title("Número de plantas por fuente de energía")
ax1.set_xlabel("Fuente primaria de energía")
ax1.set_ylabel("Número de plantas")

plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig1)

# -----------------------------
# GRÁFICO 2 - BOXPLOT
# -----------------------------

st.write("Distribución de la capacidad instalada")

fig2, ax2 = plt.subplots(figsize=(10, 4))

sns.boxplot(
    data=df_filtrado,
    x="capacity_mw",
    ax=ax2
)

ax2.set_title("Distribución de la capacidad instalada")
ax2.set_xlabel("Capacidad instalada (MW)")

plt.tight_layout()

st.pyplot(fig2)

# -----------------------------
# GRÁFICO 3 - SCATTER PLOT
# -----------------------------

st.write("Relación entre capacidad instalada y generación eléctrica estimada")

# Eliminar registros sin datos en las variables utilizadas
df_scatter = df_filtrado.dropna(
    subset=["capacity_mw", "estimated_generation_gwh"]
)

fig3, ax3 = plt.subplots(figsize=(10, 6))

sns.scatterplot(
    data=df_scatter,
    x="capacity_mw",
    y="estimated_generation_gwh",
    hue="fuel1",
    alpha=0.6,
    ax=ax3
)

ax3.set_title(
    "Relación entre capacidad instalada y generación eléctrica estimada"
)

ax3.set_xlabel("Capacidad instalada (MW)")
ax3.set_ylabel("Generación eléctrica estimada (GWh)")

plt.tight_layout()

st.pyplot(fig3)
# -----------------------------
# VALIDACIÓN ESTADÍSTICA
# -----------------------------

st.subheader("Validación estadística")

st.write(
    """
    Se comparó la capacidad instalada de las centrales que utilizan
    carbón con aquellas que utilizan gas.
    """
)

from scipy.stats import ttest_ind

coal = df[df["fuel1"] == "Coal"]["capacity_mw"].dropna()
gas = df[df["fuel1"] == "Gas"]["capacity_mw"].dropna()

t_stat, p_value = ttest_ind(
    coal,
    gas,
    equal_var=False
)

col1, col2 = st.columns(2)

col1.metric(
    "Capacidad promedio - Carbón",
    f"{coal.mean():,.2f} MW"
)

col2.metric(
    "Capacidad promedio - Gas",
    f"{gas.mean():,.2f} MW"
)

st.write(
    """
    Los resultados muestran que las centrales de carbón presentan,
    en promedio, una capacidad instalada mayor que las centrales de gas.
    La diferencia observada es suficientemente grande como para considerar
    que no se debe simplemente a variaciones aleatorias de los datos.
    """
)

with st.expander("Ver resultado estadístico"):
    st.write(f"Estadístico t: {t_stat:.2f}")
    st.write(f"Valor p: {p_value:.2e}")

    # -----------------------------
# HALLAZGOS PRINCIPALES
# -----------------------------

st.subheader("Hallazgos principales")

st.markdown(
    """
    ### ¿Qué se analizo?

    Se analizaron centrales eléctricas ubicadas en diferentes países,
    considerando principalmente su fuente primaria de energía, capacidad
    instalada y generación eléctrica estimada. El objetivo fue identificar
    diferencias entre tecnologías y observar cómo se distribuye la capacidad
    de generación a nivel mundial.

    ### ¿Hallazgos?

    Se identificó que las plantas presentan diferencias importantes según
    la fuente de energía utilizada. Las centrales nucleares, de carbón y de
    gas tienden a tener capacidades promedio superiores a tecnologías como
    solar, biomasa o residuos.

    También se observó que, en general, las plantas con mayor capacidad
    instalada tienden a presentar mayores niveles de generación eléctrica
    estimada. Sin embargo, existen plantas con capacidades extremadamente
    altas que se comportan como valores atípicos dentro del conjunto de datos.

    ### ¿Qué significa?

    Esto indica que no todas las tecnologías de generación eléctrica tienen
    la misma estructura. Algunas fuentes operan mediante un número menor de
    grandes centrales, mientras que otras están distribuidas en muchas
    instalaciones de menor capacidad.

    ### ¿Qué se recomendaría?

    Para evaluar la importancia de una fuente de energía no debería
    considerarse únicamente el número de plantas. También es recomendable
    analizar la capacidad instalada, la generación eléctrica y la distribución
    de las plantas entre países y tecnologías.
    """
)