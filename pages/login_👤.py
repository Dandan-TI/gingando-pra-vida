import streamlit as st
import base64
from pathlib import Path

# =========================
# CONFIGURAÇÃO DA PÁGINA
# =========================
st.set_page_config(
    page_title="Login - Gingando Pra Vida",
    page_icon="🤸‍♂️",
    layout="centered"
)

# =========================
# IMPORTAÇÃO DE AUTH
# =========================
from auth.auth import verificar_senha

# =========================
# BANCO SIMULADO (trocar depois)
# =========================
usuarios = {
    "admin": {
        "senha": "123",  # substituir por hash real
        "nome": "Administrador"
    }
}

# =========================
# SESSION STATE
# =========================
if "logado" not in st.session_state:
    st.session_state.logado = False

# =========================
# UTILITÁRIO: LOGO
# =========================
def carregar_logo(path: str) -> str | None:
    p = Path(path)
    if p.exists():
        with open(p, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return None

# =========================
# CSS
# =========================
st.markdown("""
<style>

[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #111111, #1c1c1c);
}

.block-container {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
    padding-top: 0 !important;
}

.login-title {
    text-align: center;
    font-size: 26px;
    font-weight: bold;
    color: #c9a84c;
    margin-bottom: 20px;
}

.logo-container {
    display: flex;
    justify-content: center;
    margin-bottom: 15px;
}

.logo-container img {
    width: 120px;
    border-radius: 8px;
}

.stTextInput input {
    background-color: #111 !important;
    color: white !important;
    border-radius: 6px !important;
    border: 1px solid #333 !important;
}

.stButton > button {
    width: 100%;
    background-color: #c9a84c !important;
    color: black !important;
    font-weight: bold !important;
    border-radius: 6px !important;
    height: 40px !important;
    border: none !important;
}

.stButton > button:hover {
    background-color: #b8953d !important;
}

.footer {
    text-align: center;
    margin-top: 15px;
    font-size: 12px;
    color: #777;
}

</style>
""", unsafe_allow_html=True)

# =========================
# TELA DE LOGIN
# =========================
def tela_login():
    logo = carregar_logo("templates/home/gingando pra vida.jpg")

    if logo:
        st.markdown(
            f'<div class="logo-container"><img src="data:image/jpeg;base64,{logo}"></div>',
            unsafe_allow_html=True
        )

    st.markdown('<div class="login-title">Gingando Pra Vida</div>', unsafe_allow_html=True)

    usuario = st.text_input("Usuário")
    senha   = st.text_input("Senha", type="password")

    if st.button("Entrar"):
        if not usuario or not senha:
            st.warning("Preencha todos os campos.")
        elif usuario not in usuarios:
            st.error("Usuário não encontrado.")
        elif verificar_senha(senha, usuarios[usuario]["senha"]):
            st.session_state.logado  = True
            st.session_state.usuario = usuarios[usuario]["nome"]
            st.success("Login realizado!")
            st.rerun()
        else:
            st.error("Senha incorreta.")

    st.markdown('<div class="footer">Sistema interno · Capoeira</div>', unsafe_allow_html=True)

# =========================
# ÁREA AUTENTICADA
# =========================
def sistema():
    st.title(f"Bem-vindo, {st.session_state.usuario} 👊")

    # coloque aqui os módulos/páginas do sistema

    if st.button("Sair"):
        st.session_state.logado  = False
        st.session_state.usuario = None
        st.rerun()

# =========================
# CONTROLE DE ROTA
# =========================
if st.session_state.logado:
    sistema()
else:
    tela_login()