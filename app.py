import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import sys
import os

# Asegurar que importemos src.simulation
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from src.simulation import run_simulation

# Configuración de página
st.set_page_config(
    page_title="Dinámica de Sistemas: Cadena de Suministro LED",
    page_icon="💡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos CSS personalizados para estética premium
st.markdown("""
<style>
    .kpi-card {
        background-color: #1E1E1E;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        text-align: center;
        margin-bottom: 20px;
    }
    .kpi-title {
        color: #888;
        font-size: 14px;
        font-weight: 600;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    .kpi-value {
        color: #00ADB5;
        font-size: 36px;
        font-weight: bold;
    }
    .kpi-delta {
        font-size: 16px;
        font-weight: 500;
    }
    .delta-positive { color: #00FF00; }
    .delta-negative { color: #FF4136; }
    .delta-neutral { color: #888; }
</style>
""", unsafe_allow_html=True)

st.title("💡 Optimización de la Cadena de Suministro: Bodega de Luces LED")
st.markdown("""
Este proyecto evalúa estrategias de simulación (*Dinámica de Sistemas*) orientadas a reducir los 
pedidos pendientes y mejorar el nivel de servicio mediante la implementación de un **WMS** (Warehouse Management System) 
y reorganización de slotting en el almacén de una empresa importadora.
""")

# ==================== BARRA LATERAL ====================
with st.sidebar:
    st.header("⚙️ Parámetros de Simulación")
    st.markdown("Ajusta los parámetros para evaluar diferentes escenarios.")

    with st.expander("📦 Demanda e Inventario", expanded=True):
        demanda_base = st.slider("Demanda Base (und/sem)", 1000, 5000, 2500, step=100)
        stock_objetivo = st.slider("Stock Objetivo", 10000, 40000, 20000, step=1000)
        delay_imp = st.slider("Delay de Importación (sem)", 4, 20, 10)

    with st.expander("⏱️ Tiempos de Resolución", expanded=False):
        t_resol = st.slider("Resolución Pedidos Pend. (sem)", 0.5, 5.0, 1.5, step=0.1)
        t_pick_opt = st.slider("Tiempo Picking Óptimo (seg/lín)", 30, 120, 90)
        lineas = st.slider("Líneas Promedio por Pedido", 1, 15, 5)

    with st.expander("🛠️ Estrategia (WMS + Slotting)", expanded=True):
        sem_inicio_estrategia = st.slider("Semana de Implementación", 0, 50, 16)
        
        st.markdown("**Escenario Base (Sin WMS)**")
        pm_base = st.slider("Procesos Manuales (Base)", 0.0, 1.0, 0.8, help="0 = 100% automatizado, 1 = 100% manual")
        tpb_base = st.slider("Picking Base (seg/lín)", 60, 200, 140)
        
        st.markdown("**Escenario Post-Intervención**")
        pm_estrategia = st.slider("Procesos Manuales (Mejorado)", 0.0, 1.0, 0.2)
        tpb_estrategia = st.slider("Picking Mejorado (seg/lín)", 40, 150, 100)

# ==================== EJECUCIÓN DE SIMULACIÓN ====================
# Simulamos el escenario Base
df_base = run_simulation(
    demanda_base=demanda_base, stock_objetivo=stock_objetivo, delay_imp=delay_imp,
    t_resol=t_resol, t_pick_opt=t_pick_opt, lineas=lineas, 
    pm_base=pm_base, tpb_base=tpb_base, 
    estrategia_activa=False
)

# Simulamos el escenario Estratégico
df_estr = run_simulation(
    demanda_base=demanda_base, stock_objetivo=stock_objetivo, delay_imp=delay_imp,
    t_resol=t_resol, t_pick_opt=t_pick_opt, lineas=lineas, 
    pm_base=pm_base, tpb_base=tpb_base, 
    estrategia_activa=True, sem_inicio_estrategia=sem_inicio_estrategia,
    pm_estrategia=pm_estrategia, tpb_estrategia=tpb_estrategia
)

# Métricas Generales (A la semana 104)
ns_base_mean = df_base['Nivel_Servicio'].mean()
ns_estr_mean = df_estr['Nivel_Servicio'].mean()
ns_lift = (ns_estr_mean - ns_base_mean) / ns_base_mean * 100

pend_base_mean = df_base['Pedidos_Pendientes'].mean()
pend_estr_mean = df_estr['Pedidos_Pendientes'].mean()
pend_lift = (pend_estr_mean - pend_base_mean) / pend_base_mean * 100

ventas_base_total = df_base['Ventas_Acumuladas'].iloc[-1]
ventas_estr_total = df_estr['Ventas_Acumuladas'].iloc[-1]
ventas_lift = (ventas_estr_total - ventas_base_total) / ventas_base_total * 100

# ==================== KPIS ====================
st.markdown("### 📊 Indicadores Clave de Rendimiento (Promedio Horizonte 104 sem.)")
col1, col2, col3 = st.columns(3)

def render_kpi(title, value_base, value_estr, lift, is_inverse=False):
    prefix = "+" if lift > 0 else ""
    color_class = "delta-neutral"
    if lift > 0:
        color_class = "delta-negative" if is_inverse else "delta-positive"
    elif lift < 0:
        color_class = "delta-positive" if is_inverse else "delta-negative"
        
    return f\"\"\"
    <div class="kpi-card">
        <div class="kpi-title">{title}</div>
        <div class="kpi-value">{value_estr}</div>
        <div class="kpi-delta {color_class}">({prefix}{lift:.1f}% vs Base: {value_base})</div>
    </div>
    \"\"\"

with col1:
    st.markdown(render_kpi("Nivel de Servicio Promedio", f"{ns_base_mean:.2f}", f"{ns_estr_mean:.2f}", ns_lift, False), unsafe_allow_html=True)
with col2:
    st.markdown(render_kpi("Pedidos Pendientes Promedio", f"{int(pend_base_mean)}", f"{int(pend_estr_mean)}", pend_lift, True), unsafe_allow_html=True)
with col3:
    st.markdown(render_kpi("Ventas Totales Acumuladas", f"{int(ventas_base_total):,}", f"{int(ventas_estr_total):,}", ventas_lift, False), unsafe_allow_html=True)

# ==================== GRÁFICAS ====================
st.markdown("### 📈 Visualización Dinámica de las Series de Tiempo")

# Preparamos los datos
df_base['Escenario'] = 'Base'
df_estr['Escenario'] = 'Estrategia (WMS + Slotting)'
df_all = pd.concat([df_base, df_estr])

# Layout Estilizado de Gráficos
col_fig1, col_fig2 = st.columns(2)

def make_plot(df, y_col, title, y_title, highlight_line=None):
    fig = px.line(df, x='Semana', y=y_col, color='Escenario', 
                  title=title, template="plotly_dark",
                  color_discrete_map={"Base": "#C0392B", "Estrategia (WMS + Slotting)": "#00ADB5"})
    
    if highlight_line is not None:
        fig.add_hline(y=highlight_line, line_dash="dash", line_color="#F39C12", annotation_text="Objetivo")
        
    fig.add_vline(x=sem_inicio_estrategia, line_dash="dot", line_color="#FFFFFF", annotation_text="Implementación")
    fig.update_layout(margin=dict(l=20, r=20, t=50, b=20), hovermode="x unified", legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    return fig

with col_fig1:
    fig1 = make_plot(df_all, 'Stock_Inventario', 'Evolución de Inventario', 'Unidades', stock_objetivo)
    st.plotly_chart(fig1, use_container_width=True)
    
    fig3 = make_plot(df_all, 'Nivel_Servicio', 'Nivel de Servicio (NS)', 'Proporción (0-1)')
    fig3.update_yaxes(range=[0, 1.05])
    st.plotly_chart(fig3, use_container_width=True)

with col_fig2:
    fig2 = make_plot(df_all, 'Pedidos_Pendientes', 'Pedidos Retrasados Acumulados', 'Pedidos')
    st.plotly_chart(fig2, use_container_width=True)

    fig4 = make_plot(df_all, 'Tasa_Ventas', 'Tasa de Ventas Semanal', 'Unidades/Semana')
    st.plotly_chart(fig4, use_container_width=True)

# Expander para ver los datos crudos
with st.expander("Ver Datos Crudos y Resumen Tabular"):
    tab1, tab2 = st.tabs(["Métricas Finales", "Tabla Dinámica (Head)"])
    with tab1:
        metrics_df = pd.DataFrame({
            "Indicador": ["Ns Promedio", "Pedidos Pendientes", "Tiempo Picking", "Ventas Acumuladas"],
            "Base": [f"{ns_base_mean:.2f}", f"{pend_base_mean:.0f}", f"{df_base['Tiempo_Picking'].mean():.0f}", f"{ventas_base_total:,.0f}"],
            "Estrategia": [f"{ns_estr_mean:.2f}", f"{pend_estr_mean:.0f}", f"{df_estr['Tiempo_Picking'].mean():.0f}", f"{ventas_estr_total:,.0f}"],
        })
        st.table(metrics_df)
    with tab2:
        st.write("Primeras filas del dataset Combinado:")
        st.dataframe(df_all[['Semana', 'Escenario', 'Stock_Inventario', 'Pedidos_Pendientes', 'Nivel_Servicio']].head(20))
