<div align="center">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Plotly-239120?style=for-the-badge&logo=plotly&logoColor=white" alt="Plotly">
  <img src="https://img.shields.io/badge/Vensim-Model-blue?style=for-the-badge" alt="Vensim">
</div>

# 💡 Optimización en Cadena de Suministro LED
**Dinámica de Sistemas para la Gestión Estratégica de Bodega**

▶️ **[Ver la aplicación en vivo en Streamlit](https://dinamica-de-sistemas-led-light-optimizacion-cadena-suministros.streamlit.app/)**

![Panel de Streamlit](Captura%20de%20pantalla%202026-03-09%20093808.png)

Este repositorio contiene un proyecto completo de **Ciencia de Datos y Simulación mediante Dinámica de Sistemas**, enfocado en la mejora de procesos logísticos (implementación de un **WMS** y reestructuración de **Slotting**) dentro del almacén principal de una empresa importadora y distribuidora de iluminación comercial. El proyecto integra modelos de simulación matemáticos y herramientas de visualización de Python a través de Streamlit.

---

## 🎯 Objetivo del Proyecto

El caso base simula el desempeño logístico de una bodega de iluminación analizando cómo los altos tiempos de picking manuales limitan el Nivel de Servicio, impactando las ventas de manera negativa y elevando el porcentaje de pedidos no despachados a tiempo.

A través del modelo, comparamos un horizonte de operación de **104 semanas (2 años)** con:
- 👉 **Escenario Base:** Operación 80% dependiente de herramientas manuales.
- 👉 **Estrategia Propuesta:** Automatización (implementación de WMS) que reduce los procesos manuales al 20% y el rediseño del Slotting que optimiza los tiempos de *picking* de las líneas de pedido.

## 📂 Organización del Repositorio

Para mantener las buenas prácticas de repositorios de software y Machine Learning, la información está segregada de la siguiente forma:

```bash
📦 led-supply-chain-optimization
 ┣ 📂 data/                 # Archivos de datos originales (Excel con el catálogo de productos)
 ┃ ┗ 📜 libro_productos.xlsx
 ┣ 📂 docs/                 # Documentación técnica, trabajos finales e imágenes de resultados
 ┃ ┣ 📜 simulacion_resultados.png
 ┃ ┗ 📜 trabajo_final.pdf
 ┣ 📂 models/               # Modelos estructurados matemáticos y causales de Vensim (.mdl)
 ┃ ┣ 📜 diagrama_causal.mdl
 ┃ ┣ 📜 modelo_completo.mdl
 ┃ ┗ 📜 modelo_estrategia.mdl
 ┣ 📂 notebooks/            # Cuadernos interactivos Jupyter para experimentación y EDA
 ┃ ┗ 📜 simulacion.ipynb
 ┣ 📂 src/                  # Código fuente modular
 ┃ ┗ 📜 simulation.py       # Algoritmo de resolución matemática (Método numérico de Euler)
 ┣ 📜 README.md             # Esta documentación
 ┣ 📜 app.py                # Dashboard Interactivo de alto nivel construido en Streamlit
 ┗ 📜 requirements.txt      # Manifiesto de dependencias logísticas
```

## 🚀 Cómo Poner en Marcha la Solución

Puedes interactuar directamente con el sistema de soporte a las decisiones o usar sus componentes matemáticos de forma individual:

1. **Clona o descarga este repositorio.**
2. **Instala las dependencias necesarias de la máquina de simulación.** Se recomienda un entorno virtual local (`venv` o `conda`).
   ```bash
   pip install -r requirements.txt
   ```
3. **Inicia el dashboard de Streamlit** para acceder a la simulacion en el navegador:
   ```bash
   streamlit run app.py
   ```

A partir de ahí, la aplicación se iniciará en `http://localhost:8501`. 

## 📊 Features de la Aplicación (Dashboard)

- **Parámetros en Tiempo Real:** Interfaz lateral ('Sidebar') que permite iterar dinámicamente la configuración logística (Nivel de Demanda Base, Capacidad de Stock Objetivo y Lead-Times de Importación o Distribución).
- **Indicadores de Rendimiento (KPIs):** Se calculan inmediatamente al momento de renderizar los parámetros. Indican métricas de mejora como *"Crecimiento de Ventas Totales Acumuladas"* frente a la operación no-eficiente, en porcentaje.
- **Gráficos Duales Comparativos:** Tableros visuales en *Theme Oscuro* (usando Plotly) presentando de forma superpuesta el *Escenario Base* junto con el impacto paulatino del *Escenario de Adopción de Estrategias Logísticas*.

## 👨‍💻 Acerca de

Este material fue desarrollado integrando software especializado de ingeniería empresarial (Vensim) en un backend de *Ciencia de Datos* en Python. Está construido como un sistema que demuestra la alta sinergia entre los lenguajes de modelamiento sistémico clásicos y las actuales librerías Python de analítica de datos interactiva.
