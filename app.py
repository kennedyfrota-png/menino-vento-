import streamlit as st

st.set_page_config(
    page_title="Menino Vento",
    page_icon="🍃"
)

st.title("🍃 Menino Vento")
st.write("Por Kennedy Frota")
st.markdown("---")

menu = st.sidebar.selectbox(
    "Escolha:",
    [
        "Dedicatoria",
        "Prefacio",
        "Capitulo 1",
        "Capitulo 2",
        "Capitulo 3",
        "Capitulo 4"
    ]
)

if menu == "Dedicatoria":
    st.header("Dedicatoria")
    st.write(
        "Para todos os meninos "
        "que correm com o vento "
        "e sonham sem medo."
    )

elif menu == "Prefacio":
    st.header("Prefacio")
    st.write(
        "Esta e a historia de um "
        "menino que aprendeu a "
        "voar sem sair do chao. "
        "Ele nao tinha asas, "
        "tinha coragem."
    )

elif menu == "Capitulo 1":
    st.header("Capitulo 1 - O Vento Chegou")
    st.write(
        "Numa tarde quente no "
        "interior do Ceara, o vento "
        "passou levando poeira, "
        "folhas e um sonho."
    )
    st.write(
        "O menino olhou para o ceu "
        "e disse: um dia eu vou "
        "correr mais rapido que ele."
    )

elif menu == "Capitulo 2":
    st.header("Capitulo 2 - A Corrida")
    st.write(
        "Ele treinava todo dia. "
        "Corria descalco, pulava "
        "cerca, atravessava o campo."
    )

elif menu == "Capitulo 3":
    st.header("Capitulo 3 - O Medo")
    st.write(
        "Um dia ele caiu. Machucou "
        "o joelho e quis desistir."
    )
    st.write(
        "Mas a mae disse: quem cai "
        "e levanta, voa mais alto."
    )

elif menu == "Capitulo 4":
    st.header("Capitulo 4 - O Voo")
    st.write(
        "Na festa da cidade, ele "
        "correu, correu, e sentiu "
        "que estava voando. "
        "Todo mundo aplaudiu."
    )

st.markdown("---")
st.write("Parte 1 - Continua...")