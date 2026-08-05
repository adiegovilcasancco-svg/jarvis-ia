import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="JARVIS AI", page_icon="⚡", layout="wide")

# Estilos cibernéticos en Azul Oscuro / Cian Neón
st.markdown("""
    <style>
    body { background-color: #030712; color: #38bdf8; font-family: 'Inter', sans-serif; }
    .stApp { background-color: #030712; }
    
    section[data-testid="stSidebar"] {
        background-color: #0b0f19;
        border-right: 1px solid #1e293b;
    }
    
    .stTextInput>div>div>input {
        background-color: #0f172a;
        color: #38bdf8;
        border: 1px solid #0284c7;
        box-shadow: 0 0 15px rgba(56, 189, 248, 0.2);
        border-radius: 8px;
    }
    
    .stChatMessage {
        background-color: #0f172a;
        border: 1px solid #1e293b;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# Encabezado
st.title("JARVIS")
st.caption("SISTEMA INTELIGENTE AUTÓNOMO | NÚCLEO AVANZADO OPERATIVO")

# Panel Lateral de Control
with st.sidebar:
    st.header("Configuración")
    api_key_input = st.text_input("Clave API del Cerebro (Gemini)", type="password", help="Pega tu API Key de Google AI Studio")
    modo_voz = st.toggle("Respuesta por Voz", value=False)
    
    st.markdown("---")
    st.header("Métricas del Núcleo")
    
    if "mensajes" not in st.session_state:
        st.session_state.mensajes = []
        
    num_mensajes = len(st.session_state.mensajes)
    st.metric(label="Mensajes en Memoria", value=num_mensajes)
    
    estado_cerebro = "Conectado" if api_key_input else "Modo Básico"
    st.metric(label="Estado del Cerebro", value=estado_cerebro)

    if st.button("Borrar Memoria"):
        st.session_state.mensajes = []
        st.rerun()

# Núcleo Holográfico Visual
html_jarvis_blue = """
<div style="display: flex; justify-content: center; align-items: center; height: 320px; background-color: #030712;">
    <div class="jarvis-container">
        <div class="outer-ring"></div>
        <div class="dashed-ring"></div>
        <div class="inner-ring"></div>
        <div class="core-plasma"></div>
        <div class="core-wave"></div>
    </div>
</div>

<style>
.jarvis-container {
    position: relative; width: 250px; height: 250px;
    display: flex; justify-content: center; align-items: center;
}
.outer-ring {
    position: absolute; width: 240px; height: 240px;
    border: 2px solid rgba(14, 165, 233, 0.3);
    border-top: 3px solid #38bdf8; border-bottom: 3px solid #0284c7;
    border-radius: 50%; animation: rotateClockwise 12s linear infinite;
    box-shadow: 0 0 25px rgba(56, 189, 248, 0.25);
}
.dashed-ring {
    position: absolute; width: 180px; height: 180px;
    border: 3px dashed rgba(56, 189, 248, 0.6); border-radius: 50%;
    animation: rotateCounterClockwise 8s linear infinite;
}
.inner-ring {
    position: absolute; width: 120px; height: 120px;
    border: 2px solid transparent; border-left: 4px solid #7dd3fc; border-right: 4px solid #0369a1;
    border-radius: 50%; animation: rotateClockwise 4s linear infinite;
}
.core-plasma {
    position: absolute; width: 70px; height: 70px;
    background: radial-gradient(circle, #e0f2fe 0%, #38bdf8 45%, #0284c7 80%, transparent 100%);
    border-radius: 50%; box-shadow: 0 0 30px #38bdf8, 0 0 70px #0284c7;
    animation: pulseCore 1.5s ease-in-out infinite alternate;
}
.core-wave {
    position: absolute; width: 85px; height: 85px;
    border: 2px solid rgba(125, 211, 252, 0.7); border-radius: 50%;
    animation: waveExpand 2.2s cubic-bezier(0.1, 0.8, 0.3, 1) infinite;
}
@keyframes rotateClockwise { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
@keyframes rotateCounterClockwise { 0% { transform: rotate(0deg); } 100% { transform: rotate(-360deg); } }
@keyframes pulseCore { 0% { transform: scale(0.88); opacity: 0.8; } 100% { transform: scale(1.12); opacity: 1.0; } }
@keyframes waveExpand { 0% { transform: scale(0.85); opacity: 1; } 100% { transform: scale(2.1); opacity: 0; } }
</style>
"""

st.components.v1.html(html_jarvis_blue, height=330)

# Renderizar Historial
for msg in st.session_state.mensajes:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Interacción
if prompt := st.chat_input("Escribe una orden o pregunta a JARVIS..."):
    st.session_state.mensajes.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("JARVIS está analizando..."):
            if api_key_input:
                try:
                    genai.configure(api_key=api_key_input.strip())
                    
                    # Directiva de personalidad de JARVIS
                    prompt_sistema = (
                        "Eres JARVIS, una Inteligencia Artificial avanzada, formal, altamente eficiente "
                        "y servicial. Te diriges al usuario con respeto y un tono tecnológico profesional. "
                        "Responde de manera concisa y clara."
                    )
                    prompt_completo = f"{prompt_sistema}\n\nUsuario: {prompt}"

                    model = genai.GenerativeModel('gemini-1.5-flash')
                    response = model.generate_content(prompt_completo)
                    respuesta = response.text
                except Exception as e:
                    respuesta = f"Error en el núcleo neural: {str(e)}"
            else:
                respuesta = f"[Modo Básico]: He recibido '{prompt}'. Ingresa tu API Key en el panel lateral para activar mi razonamiento completo."

        st.write(respuesta)
        st.session_state.mensajes.append({"role": "assistant", "content": respuesta})

    if modo_voz:
        texto_limpio = respuesta.replace("'", "").replace("\n", " ")
        js_speech = f"""
        <script>
            window.speechSynthesis.cancel();
            var msg = new SpeechSynthesisUtterance('{texto_limpio}');
            msg.lang = 'es-ES';
            msg.rate = 1.0;
            window.speechSynthesis.speak(msg);
        </script>
        """
        st.components.v1.html(js_speech, height=0)