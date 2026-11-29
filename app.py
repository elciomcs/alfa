import asyncio
import base64
import html
import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

try:
    import edge_tts
except ImportError:
    edge_tts = None


st.set_page_config(
    page_title="Manual Prático do Amor a DEUS e as PESSOAS",
    page_icon="❤️",
    layout="centered",
)

st.markdown(
    """
    <style>
    .hero-title-wrap{
        position: relative;
        overflow: hidden;
        min-height: 180px;
        border-radius: 22px;
        margin: 0 0 0.6rem 0;
        display:flex;
        align-items:center;
        justify-content:center;
        background:
            radial-gradient(circle at 50% 50%, rgba(255,247,180,0.24) 0%, rgba(255,220,70,0.10) 34%, rgba(255,220,70,0) 72%),
            linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
    }
    .hero-title-wrap::before{
        content:"";
        position:absolute;
        inset:0;
        background:
            radial-gradient(circle at center,
                rgba(255,255,255,0.26) 0%,
                rgba(255,240,130,0.22) 14%,
                rgba(255,220,70,0.14) 30%,
                rgba(255,205,40,0.05) 48%,
                rgba(255,205,40,0) 72%);
        animation: heroGlowBreath 3.3s ease-in-out infinite;
        pointer-events:none;
    }
    .hero-core{
        position:absolute;
        left:50%;
        top:50%;
        width:72px;
        height:72px;
        transform:translate(-50%,-50%);
        border-radius:50%;
        background: radial-gradient(circle,
            rgba(255,255,255,1) 0%,
            rgba(255,255,215,0.98) 18%,
            rgba(255,235,110,0.88) 40%,
            rgba(255,210,50,0.36) 66%,
            rgba(255,210,50,0) 100%);
        box-shadow:
            0 0 18px rgba(255,255,255,0.98),
            0 0 48px rgba(255,240,130,0.94),
            0 0 95px rgba(255,215,65,0.78),
            0 0 160px rgba(255,190,25,0.55);
        animation: heroCorePulse 3.3s ease-in-out infinite;
        pointer-events:none;
    }
    .hero-ray{
        position:absolute;
        left:50%;
        top:50%;
        width:480px;
        height:6px;
        transform-origin:center;
        background: linear-gradient(90deg,
            transparent 0%,
            rgba(255,220,70,0.08) 20%,
            rgba(255,244,160,0.54) 42%,
            rgba(255,255,255,0.98) 50%,
            rgba(255,244,160,0.54) 58%,
            rgba(255,220,70,0.08) 80%,
            transparent 100%);
        box-shadow:
            0 0 10px rgba(255,235,120,0.70),
            0 0 24px rgba(255,210,55,0.40);
        animation: heroRayPulse 3.3s ease-in-out infinite;
        pointer-events:none;
        opacity:0.6;
    }
    .hero-ray.r1{transform:translate(-50%,-50%) rotate(0deg);}
    .hero-ray.r2{transform:translate(-50%,-50%) rotate(22.5deg);}
    .hero-ray.r3{transform:translate(-50%,-50%) rotate(45deg);}
    .hero-ray.r4{transform:translate(-50%,-50%) rotate(67.5deg);}
    .hero-ray.r5{transform:translate(-50%,-50%) rotate(90deg);}
    .hero-ray.r6{transform:translate(-50%,-50%) rotate(112.5deg);}
    .hero-ray.r7{transform:translate(-50%,-50%) rotate(135deg);}
    .hero-ray.r8{transform:translate(-50%,-50%) rotate(157.5deg);}
    .hero-title{
        position:relative;
        z-index:2;
        font-size: 2rem;
        line-height:1.2;
        font-weight:800;
        text-align:center;
        padding: 1rem 1.2rem;
        color: black;
        text-shadow:
            0 1px 1px rgba(255,255,255,0.45),
            0 0 10px rgba(255,238,120,0.32);
    }
    @keyframes heroGlowBreath{
        0%,100%{opacity:0.40; filter:brightness(0.88); transform:scale(0.92);}
        50%{opacity:1; filter:brightness(1.42); transform:scale(1.10);}
    }
    @keyframes heroCorePulse{
        0%,100%{opacity:0.58; transform:translate(-50%,-50%) scale(0.78);}
        50%{opacity:1; transform:translate(-50%,-50%) scale(1.28);}
    }
    @keyframes heroRayPulse{
        0%,100%{opacity:0.22; width:300px; filter:brightness(0.90);}
        50%{opacity:0.96; width:560px; filter:brightness(1.50);}
    }
    </style>

    <div class="hero-title-wrap">
        <div class="hero-ray r1"></div>
        <div class="hero-ray r2"></div>
        <div class="hero-ray r3"></div>
        <div class="hero-ray r4"></div>
        <div class="hero-ray r5"></div>
        <div class="hero-ray r6"></div>
        <div class="hero-ray r7"></div>
        <div class="hero-ray r8"></div>
        <div class="hero-core"></div>
        <div class="hero-title">❤️ Manual Prático do Amor a DEUS e as PESSOAS</div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    "**Coloque os 2 Fones no Ouvido, escolha a Opção abaixo e clique em iniciar.**"
)


@st.cache_data(show_spinner=False, ttl=60 * 60 * 24 * 7)
def gerar_vozes(textos, voz, rate="-14%", pitch="-2Hz"):
    if edge_tts is None:
        return tuple(b"" for _ in textos)

    async def executar():
        saidas = []

        for texto in textos:
            dados = bytearray()

            tts = edge_tts.Communicate(
                text=texto,
                voice=voz,
                rate=rate,
                pitch=pitch,
            )

            async for chunk in tts.stream():
                if chunk.get("type") == "audio":
                    dados.extend(chunk.get("data", b""))

            saidas.append(bytes(dados))

        return tuple(saidas)

    loop = asyncio.new_event_loop()

    try:
        return loop.run_until_complete(executar())
    finally:
        loop.close()


def data_uri(dados):
    return (
        "data:audio/mpeg;base64,"
        + base64.b64encode(dados).decode("ascii")
    )


def tocar_sessao(etapa, voz):
    intros = etapa.get("intros")

    if intros:
        intro_chaves = list(intros.keys())
        intro_textos = [intros[chave] for chave in intro_chaves]
    else:
        intro_chaves = ["padrao"]
        intro_textos = [etapa["intro"]]

    after_hum_texto = etapa.get("after_hum")

    textos = (
        intro_textos
        + ([after_hum_texto] if after_hum_texto else [])
        + [texto for _, texto in etapa["prompts"]]
    )

    if edge_tts is None:
        st.error("Instale a dependência edge-tts.")
        return

    with st.spinner("Preparando a voz..."):
        try:
            clips = gerar_vozes(tuple(textos), voz)
        except Exception as exc:
            st.error("Não foi possível gerar a narração.")
            st.caption(type(exc).__name__)
            return

    if not clips or not clips[0]:
        st.error("A narração não foi gerada.")
        return

    intro_clips = clips[:len(intro_textos)]

    after_hum_clip = None
    prompt_inicio = len(intro_textos)

    if after_hum_texto:
        after_hum_clip = clips[prompt_inicio]
        prompt_inicio += 1

    prompt_clips = clips[prompt_inicio:]

    intro_sources = {
        chave: data_uri(clip)
        for chave, clip in zip(intro_chaves, intro_clips)
    }

    prompts = [
        {
            "at": float(segundo),
            "src": data_uri(clip),
        }
        for (segundo, _), clip in zip(
            etapa["prompts"],
            prompt_clips,
        )
    ]

    template_path = Path(__file__).with_name("player.html")

    if not template_path.exists():
        st.error("Arquivo player.html não encontrado.")
        return

    template = template_path.read_text(encoding="utf-8")

    musica_src = None
    musica_arquivo = etapa.get("musica_arquivo")

    hum_example_src = None

    if etapa["modo"] in ("amor", "proximo"):
        hum_path = Path(__file__).with_name("humming_exemplo.mp3")

        if not hum_path.exists():
            st.error(
                "Arquivo humming_exemplo.mp3 não encontrado. "
                "Mantenha-o na mesma pasta de app.py."
            )
            return

        hum_example_src = data_uri(
            hum_path.read_bytes()
        )

    # Música de espera global.
    # O arquivo alfaeomega.mp3 deve permanecer no mesmo diretório
    # de app.py no repositório do GitHub.
    waiting_music_path = Path(__file__).with_name("alfaeomega_espera_96k.mp3")

    if waiting_music_path.exists():
        waiting_music_src = data_uri(
            waiting_music_path.read_bytes()
        )
    else:
        waiting_music_src = None
        st.error(
            "Arquivo alfaeomega_espera_96k.mp3 não encontrado. "
            "Mantenha esse arquivo na mesma pasta de app.py no GitHub."
        )

    if musica_arquivo:
        musica_path = Path(__file__).with_name(musica_arquivo)

        if not musica_path.exists():
            st.error(f"Arquivo de música não encontrado: {musica_arquivo}")
            return

        musica_src = data_uri(musica_path.read_bytes())

    codigo = (
        template
        .replace("__TITLE__", html.escape(etapa["titulo"]))
        .replace(
            "__INTROS__",
            json.dumps(intro_sources, ensure_ascii=False),
        )
        .replace(
            "__PROMPTS__",
            json.dumps(prompts, ensure_ascii=False),
        )
        .replace(
            "__AFTER_HUM__",
            json.dumps(
                data_uri(after_hum_clip)
                if after_hum_clip
                else None,
                ensure_ascii=False,
            ),
        )
        .replace(
            "__HUM_EXAMPLE__",
            json.dumps(
                hum_example_src,
                ensure_ascii=False,
            ),
        )
        .replace(
            "__DURATION__",
            str(float(etapa["duracao"])),
        )
        .replace(
            "__MODE__",
            json.dumps(etapa["modo"]),
        )
        .replace(
            "__BACKGROUND_MUSIC__",
            json.dumps(musica_src, ensure_ascii=False),
        )
        .replace(
            "__WAITING_MUSIC__",
            json.dumps(waiting_music_src, ensure_ascii=False),
        )
    )

    components.html(
        codigo,
        height=540,
        scrolling=False,
    )


def roteiro_anseio(anseio):
    desejo = (anseio or "").strip()

    foco = (
        f"O seu anseio é: {desejo}. "
        if desejo
        else "Escolha um anseio verdadeiro e significativo. "
    )

    return {
        "titulo": "Anseio e Propósito",
        "modo": "anseio",
        "duracao": 5 * 60,
        "musica_arquivo": "conexao_arcanjo_miguel_item3_96k.mp3",
        "intro": (
            "Encontre uma posição confortável. "
            "Observe a respiração e o coração. "
            + foco
            + "Agora entre nessa realidade pelos seus próprios olhos. "
            "Não se veja de fora. "
            "Observe o ambiente, os sons, sua postura e sua respiração. "
            "Sinta como é viver essa realidade. "
            "Permaneça dentro dessa experiência."
        ),
        "prompts": [
            (
                75,
                "Permaneça dentro da cena. "
                "Observe os detalhes ao seu redor e sinta essa realidade no corpo.",
            ),
            (
                175,
                "Aprofunde essa sensação. "
                "Sinta como você pensa, respira e vive estando nessa realidade.",
            ),
            (
                255,
                "Permaneça nessa realidade. "
                "Sinta o que tem que acontecer hoje.",
            ),
        ],
    }


ETAPAS = {
    "1 · Amor a DEUS": {
        "titulo": "Amor a DEUS",
        "modo": "amor",
        "duracao": 7 * 60,
        "musica_arquivo": "yeshua_item1.mp3",
        "intros": {
            "manha": (
                "Encontre uma posição confortável. "
                "Coloque uma das mãos sobre o coração. "
                "Feche os olhos. "
                "Inspire suavemente e expire devagar. "
                "Agradeça a DEUS por ter dado mais um dia em sua vida. "
                "Sinta esta gratidão por este novo dia que está começando, "
                "com DEUS ao seu lado. "
                "Converse com Ele agora e expresse esta gratidão. "
                "Veja, nos detalhes, tudo o que DEUS está proporcionando a você "
                "nesta manhã, desde o presente de estar vivendo este novo dia "
                "até aquilo que começa a se realizar. "
                "Agora você vai ouvir um exemplo do som que fará durante a expiração. "
                "Apenas escute."
            ),
            "tarde": (
                "Encontre uma posição confortável. "
                "Coloque uma das mãos sobre o coração. "
                "Feche os olhos. "
                "Inspire suavemente e expire devagar. "
                "Agradeça a DEUS por tudo o que já aconteceu até este momento. "
                "Veja, nos detalhes, o que Ele já fez por você hoje, "
                "suas realizações e tudo o que viveu. "
                "Mesmo quando algo não aconteceu da maneira que você esperava, "
                "agradeça, porque pode ser uma nova direção que DEUS vai revelar a você. "
                "Agora você vai ouvir um exemplo do som que fará durante a expiração. "
                "Apenas escute."
            ),
            "noite": (
                "Encontre uma posição confortável. "
                "Coloque uma das mãos sobre o coração. "
                "Feche os olhos. "
                "Inspire suavemente e expire devagar. "
                "Agradeça a DEUS por mais um dia em sua vida. "
                "Veja os pequenos detalhes que DEUS proporcionou ao longo deste dia. "
                "Converse com Ele agora e expresse esta gratidão. "
                "Sinta Ele cuidando de você enquanto você se prepara para descansar. "
                "Veja, nos detalhes, tudo o que DEUS fez por você hoje, "
                "desde o viver deste dia até as suas realizações. "
                "Agradeça também quando algo não aconteceu da maneira que você esperava, "
                "porque pode ser uma nova direção que DEUS vai revelar a você. "
                "Agora você vai ouvir um exemplo do som que fará durante a expiração. "
                "Apenas escute."
            ),
        },
        "after_hum": (
            "Vamos fazer juntos agora. "
            "Inspire pelo nariz durante quatro segundos. "
            "Depois solte o ar lentamente durante oito segundos e faça o som junto comigo."
        ),
        "prompts": [],
    },

    "2 · Amor ao Próximo": {
        "titulo": "Amor ao Próximo e Empatia",
        "modo": "proximo",
        "duracao": 5 * 60,
        "musica_arquivo": "for_the_one_item2_96k.mp3",
        "intro": (
            "Traga uma pessoa à mente ou alguém que você tenha visto hoje. "
            "Reconheça que essa pessoa possui uma história, medos, desejos e necessidades. "
            "Deseje sinceramente o bem dela. "
            "Permita que a empatia seja uma ponte para o Amor. "
            "Agora você vai ouvir um exemplo do som que fará durante a expiração. "
            "Apenas escute."
        ),
        "after_hum": (
            "Vamos fazer juntos agora. "
            "Inspire pelo nariz durante quatro segundos. "
            "Depois solte o ar lentamente durante oito segundos e faça o som junto comigo."
        ),
        "prompts": [
            (
                75,
                "O que você realmente sabe ou imagina sobre o que esta pessoa esteja passando?",
            ),
            (
                175,
                "O que ela pode estar sentindo ou precisando?",
            ),
            (
                255,
                "Envie esta vibração de Amor à pessoa e imagine o bem-estar dela ao receber.",
            ),
        ],
    },

    "4 · Integração Noturna": {
        "titulo": "Integração Noturna",
        "modo": "noturno",
        "duracao": 60 * 60,
        "intro": (
            "Esta é a última etapa. "
            "Você não precisa usar fones de ouvido nesta etapa. "
            "Pode deixar o volume baixo para dormir. "
            "Relaxe a testa, os olhos, a mandíbula e os ombros. "
            "Respire devagar. "
            "Recorde algo bom deste dia e agradeça. "
            "Se algum pensamento aparecer, observe sem precisar segui-lo. "
            "Agora apenas descanse."
        ),
        "prompts": [],
    },
}


with st.sidebar:
    voz_nome = st.radio(
        "Voz",
        ["Feminina", "Masculina"],
        horizontal=True,
    )

voz = (
    "pt-BR-FranciscaNeural"
    if voz_nome == "Feminina"
    else "pt-BR-AntonioNeural"
)

etapa_nome = st.radio(
    "Etapa",
    [
        "1 · Amor a DEUS",
        "2 · Amor ao Próximo",
        "3 · Anseio e Propósito",
        "4 · Integração Noturna",
    ],
)

if etapa_nome.startswith("3"):
    anseio = st.text_area(
        "Qual é o seu anseio?",
        key="anseio",
    )
    etapa = roteiro_anseio(anseio)
else:
    etapa = ETAPAS[etapa_nome]

st.subheader(etapa["titulo"])

tocar_sessao(etapa, voz)


if etapa_nome.startswith("1"):
    pass


elif etapa_nome.startswith("2"):
    st.text_input(
        "Em quem você deseja concentrar a prática?",
        key="pessoa",
    )

    st.text_input(
        "Que ação de Amor você pode realizar?",
        key="acao_proximo",
    )


elif etapa_nome.startswith("3"):
    st.text_input(
        "O que você sente que tem que acontecer hoje?",
        key="proximo_passo",
    )
