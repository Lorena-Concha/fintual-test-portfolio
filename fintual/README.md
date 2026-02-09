Fintual Portfolio Rebalancer Test
🚀 Demo Rápida
bash
pip install streamlit
streamlit run app.py
Abrir: http://localhost:8501

📁 Estructura del Proyecto
text
FINTUAL/
├── app.py          # Frontend interactivo (Streamlit)
├── portafolio.py   # Backend lógico (Stock + Portfolio)
└── README.md       # Este archivo
✨ Funcionalidades
✅ Inputs dinámicos: Cambia cantidades y precios en vivo

✅ Rebalanceo automático: Calcula buy/sell exacto

✅ Pesos actuales vs objetivo: Métricas en tiempo real

✅ Tolerancia mínima: Evita trades innecesarios (<$0.01)

📊 Ejemplo de Uso
text
Entrada:
META: 100 acciones @ $150 = $15,000 (60%)
AAPL: 50 acciones @ $200  = $10,000 (40%)
Objetivo: META 40% / AAPL 60%

Resultado:
🔴 META: SELL 33.33 acciones
🟢 AAPL: BUY 25.0 acciones
🛠️ Instalación Paso a Paso
1. Descargar
bash
git clone https://github.com/tuusuario/fintual-test
cd fintual-test
2. Instalar dependencias
bash
pip install streamlit
3. Ejecutar
bash
streamlit run app.py
4. Abrir navegador
text
http://localhost:8501
🎯 Lógica del Rebalanceo
text
1. Valor actual = cantidad × precio_actual
2. Peso actual = valor_actual / valor_total  
3. Valor objetivo = valor_total × allocation_objetivo
4. Diferencia = objetivo - actual
5. Shares = diferencia / precio_actual
📈 Screenshot Demo
(Agregar tu screenshot aquí)

text
[Sliders META/AAPL] → [Botón] → [Plan buy/sell colorido]
👨‍💻 Tecnologías
Python 3.8+

Streamlit (UI reactiva)

Dataclasses (modelado limpio)

📧 Contacto
Lorena Concha - Frontend Developer
lorena.concha30@gmail.com - Quilpue, CL