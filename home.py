import streamlit as st
import base64
from io import BytesIO

# =============================================================================
# CONFIGURAÇÃO DA PÁGINA
# =============================================================================
st.set_page_config(
    page_title="Gingando Pra Vida",
    page_icon="🤸‍♂️",
    layout="wide"
)


def carregar_imagem(caminho):
    try:
        with open(caminho, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return ""


# =============================================================================
# ESTILOS GLOBAIS
# =============================================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Lato:wght@300;400;700&display=swap');

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: #1a1a1a; }
::-webkit-scrollbar-thumb { background: #c9a84c; border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: #e6c46a; }

/* ── Fundo e layout ── */
[data-testid="stAppViewContainer"] {
    background-color: #111111 !important;
    background-image:
        radial-gradient(ellipse at 20% 0%, rgba(201,168,76,0.08) 0%, transparent 60%),
        radial-gradient(ellipse at 80% 100%, rgba(201,168,76,0.06) 0%, transparent 60%);
}
[data-testid="stHeader"],
[data-testid="stToolbar"] {
    background-color: #111111 !important;
}
[data-testid="stMainBlockContainer"] {
    padding-top: 0 !important;
}

/* ── Texto padrão ── */
body, p, div { color: #e8e0d0; font-family: 'Lato', sans-serif; }

/* ── Remove margens extras do Streamlit ── */
.block-container { padding: 0 2rem 4rem 2rem !important; max-width: 1200px; margin: auto; }

/* ── Captions das imagens ── */
[data-testid="stImage"] p {
    color: #888 !important;
    font-size: 12px !important;
    font-family: 'Lato', sans-serif !important;
    letter-spacing: 1px;
    text-transform: uppercase;
}

/* ── Divisor dourado ── */
.divider {
    width: 80px;
    height: 3px;
    background: linear-gradient(90deg, transparent, #c9a84c, transparent);
    margin: 0 auto 2rem auto;
    border: none;
}

/* ── Hero ── */
.hero {
    text-align: center;
    padding: 4rem 1rem 3rem 1rem;
    position: relative;
}
.hero-badge {
    display: inline-block;
    font-family: 'Lato', sans-serif;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: #c9a84c;
    border: 1px solid rgba(201,168,76,0.4);
    padding: 6px 20px;
    border-radius: 2px;
    margin-bottom: 1.5rem;
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(48px, 8vw, 96px);
    font-weight: 900;
    color: #ffffff;
    line-height: 1.0;
    letter-spacing: -2px;
    margin: 0 0 0.5rem 0;
}
.hero-title span { color: #c9a84c; }
.hero-subtitle {
    font-family: 'Lato', sans-serif;
    font-size: 13px;
    font-weight: 300;
    letter-spacing: 6px;
    text-transform: uppercase;
    color: #888;
    margin-bottom: 2rem;
}
.hero-info {
    font-family: 'Lato', sans-serif;
    font-size: 15px;
    color: #b0a898;
    line-height: 2;
    margin-bottom: 0.5rem;
}
.hero-info strong { color: #e8e0d0; font-weight: 700; }

/* ── Seção ── */
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 36px;
    font-weight: 700;
    color: #ffffff;
    text-align: center;
    margin: 3rem 0 0.5rem 0;
}
.section-label {
    font-family: 'Lato', sans-serif;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: #c9a84c;
    text-align: center;
    margin-bottom: 0.25rem;
}

/* ── Card do juramento ── */
.oath-card {
    background: linear-gradient(135deg, #1c1c1c 0%, #222222 100%);
    border: 1px solid rgba(201,168,76,0.2);
    border-left: 4px solid #c9a84c;
    border-radius: 4px;
    padding: 2.5rem 3rem;
    margin: 2rem auto;
    max-width: 700px;
    position: relative;
}
.oath-card::before {
    content: '"';
    font-family: 'Playfair Display', serif;
    font-size: 120px;
    color: rgba(201,168,76,0.08);
    position: absolute;
    top: -20px;
    left: 20px;
    line-height: 1;
}
.oath-text {
    font-family: 'Lato', sans-serif;
    font-size: 16px;
    font-weight: 300;
    color: #c8bfa8;
    line-height: 2;
    text-align: center;
}
.oath-footer {
    font-family: 'Playfair Display', serif;
    font-size: 18px;
    font-weight: 700;
    color: #c9a84c;
    text-align: center;
    margin-top: 1.5rem;
    letter-spacing: 2px;
}

/* ── Galeria ── */
.gallery {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 16px;
    margin: 2rem auto;
    max-width: 900px;
}
.gallery-item {
    width: calc(33% - 16px);
    position: relative;
    overflow: hidden;
    border-radius: 4px;
    border: 1px solid rgba(201,168,76,0.15);
}
.gallery-item::after {
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(to top, rgba(0,0,0,0.5) 0%, transparent 60%);
    pointer-events: none;
}
.gallery-item img {
    width: 100%;
    height: 280px;
    object-fit: cover;
    display: block;
    transition: transform 0.4s ease;
    filter: sepia(20%) brightness(0.9);
}
.gallery-item:hover img { transform: scale(1.05); filter: sepia(0%) brightness(1); }

@media (max-width: 768px) {
    .gallery-item { width: calc(50% - 16px); }
}
@media (max-width: 480px) {
    .gallery-item { width: 100%; }
    .oath-card { padding: 1.5rem; }
}

/* ── Footer ── */
.footer {
    text-align: center;
    padding: 3rem 1rem 2rem 1rem;
    border-top: 1px solid rgba(201,168,76,0.15);
    margin-top: 4rem;
    color: #555;
    font-size: 13px;
    letter-spacing: 2px;
    text-transform: uppercase;
}
</style>
""", unsafe_allow_html=True)


# =============================================================================
# HERO
# =============================================================================
st.markdown("""
<div class="hero">
    <div class="hero-badge">🤸 Grupo de Capoeira</div>
    <h1 class="hero-title">Gingando<br><span>Pra Vida</span></h1>
    <p class="hero-subtitle">Tradição · Arte · Movimento</p>
    <div class="divider"></div>
    <div class="hero-info">
        <strong>Mestre Olavo Piá</strong> &nbsp;·&nbsp; <strong>Contra Mestre Lello Tucano</strong>
    </div>
    <div class="hero-info">
        📍 Rua Caiçara do Rio do Vento, n° 1032
    </div>
    <div class="hero-info" style="color: #666; font-size: 13px;">
        Ao lado do ponto final da Perua Guilhermina final 10
    </div>
</div>
""", unsafe_allow_html=True)


# =============================================================================
# FOTOS PRINCIPAIS (logo + mestre lado a lado)
# =============================================================================
col1, col2 = st.columns(2, gap="medium")
with col1:
    st.image(
        "templates/home/gingando pra vida.jpg",
        caption="Logo · Gingando Pra Vida",
        use_container_width=True
    )
with col2:
    st.image(
        "templates/home/Mestre lelo.png",
        caption="Contra Mestre Lello Tucano",
        use_container_width=True
    )


# =============================================================================
# JURAMENTO
# =============================================================================
st.markdown('<p class="section-label">Nossos Valores</p>', unsafe_allow_html=True)
st.markdown('<h2 class="section-title">Juramento do Grupo</h2>', unsafe_allow_html=True)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="oath-card">
    <div class="oath-text">
        Eu juro respeitar meus amigos na roda de capoeira<br>
        Agir com lealdade<br>
        Autocontrole e disciplina<br>
        Respeitar os fundamentos e as tradições da capoeira<br>
        E somente fazer uso dela quando eu estiver em perigo<br>
        Respeitar meu mestre e zelar pela minha academia<br>
        Tornando-a um lugar de respeito<br>
        Companheirismo<br>
        A amizade e o amor ao próximo prevalecerão sempre
    </div>
    <div class="oath-footer">✊ Gingando Pra Vida, Salve!</div>
</div>
""", unsafe_allow_html=True)


# =============================================================================
# HORÁRIO DAS AULAS
# =============================================================================
st.markdown('<p class="section-label" style="margin-top:3rem">Agenda</p>', unsafe_allow_html=True)
st.markdown('<h2 class="section-title">Horário das Aulas</h2>', unsafe_allow_html=True)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

col_esp1, col_img, col_esp2 = st.columns([1, 2, 1])
with col_img:
    st.image(
        "templates/home/horario das aulas.jpg",
        caption="Grade de horários",
        use_container_width=True
    )


# =============================================================================
# GALERIA DE ALUNOS
# =============================================================================
st.markdown('<p class="section-label" style="margin-top:3rem">Nossa Família</p>', unsafe_allow_html=True)
st.markdown('<h2 class="section-title">Nossos Alunos</h2>', unsafe_allow_html=True)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# Lista de imagens e nomes — adicione quantas quiser aqui
alunos = [
    ("templates/home/alunos/Coiote.png",  "Coiote"),
    ("templates/home/alunos/Sorriso.png", "Sorriso"),
    ("templates/home/alunos/Zangada.png", "Zangada"),
    # ("templates/home/alunos/OutroAluno.png", "Nome"),  ← adicione mais assim
]

# Exibe em fileiras de 4
COLUNAS = 4
for i in range(0, len(alunos), COLUNAS):
    grupo = alunos[i:i + COLUNAS]
    cols = st.columns(len(grupo))
    for col, (caminho, nome) in zip(cols, grupo):
        with col:
            st.image(caminho, caption=nome, use_container_width=True)


# =============================================================================
# FOOTER
# =============================================================================
st.markdown("""
<div class="footer">
    © Grupo Gingando Pra Vida &nbsp;·&nbsp; Mestre Olavo Piá
</div>
""", unsafe_allow_html=True)