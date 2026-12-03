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
        "Capitulo 4",
        "Capitulo 5",
        "Capitulo 6",
        "Capitulo 7",
        "Capitulo 8",
        "Capitulo 9",
        "Capitulo 10"
    ]
)

if menu == "Dedicatoria":
    st.header("Dedicatoria")
    st.write("Para todos os meninos que correm com o vento e sonham sem medo.")

elif menu == "Prefacio":
    st.header("Prefacio")
    st.write("Esta e a historia de um menino que aprendeu a voar sem sair do chao. Ele nao tinha asas, tinha coragem.")

elif menu == "Capitulo 1":
    st.header("Capitulo 1 - O Vento Chegou")
    st.write("Numa tarde quente no interior do Ceara, o vento passou levando poeira, folhas e um sonho.")
    st.write("O menino olhou para o ceu e disse: um dia eu vou correr mais rapido que ele.")

elif menu == "Capitulo 2":
    st.header("Capitulo 2 - A Corrida")
    st.write("Ele treinava todo dia. Corria descalco, pulava cerca, atravessava o campo.")

elif menu == "Capitulo 3":
    st.header("Capitulo 3 - O Medo")
    st.write("Um dia ele caiu. Machucou o joelho e quis desistir.")
    st.write("Mas a mae disse: quem cai e levanta, voa mais alto.")

elif menu == "Capitulo 4":
    st.header("Capitulo 4 - O Voo")
    st.write("Na festa da cidade, ele correu, correu, e sentiu que estava voando. Todo mundo aplaudiu.")

elif menu == "Capitulo 5":
    st.header("Capitulo 5 - O Desafio")
    st.write("Chegou um menino novo na cidade, que dizia ser mais rapido que o vento.")
    st.write("Todo mundo queria ver quem ganhava a corrida.")

elif menu == "Capitulo 6":
    st.header("Capitulo 6 - A Grande Corrida")
    st.write("No dia da corrida, a cidade toda parou para assistir.")
    st.write("Os dois correram lado a lado, sem ninguem desistir.")

elif menu == "Capitulo 7":
    st.header("Capitulo 7 - A Queda")
    st.write("No meio do caminho, o amigo tropecou e caiu.")
    st.write("O Menino Vento parou, voltou e ajudou ele a levantar.")

elif menu == "Capitulo 8":
    st.header("Capitulo 8 - Juntos")
    st.write("Eles cruzaram a linha de chegada juntos, de maos dadas.")
    st.write("Todo mundo aplaudiu, porque vencer junto e melhor.")

elif menu == "Capitulo 9":
    st.header("Capitulo 9 - O Segredo")
    st.write("O segredo nao era correr mais rapido. Era nao deixar ninguem para tras.")

elif menu == "Capitulo 10":
    st.header("Capitulo 10 - Menino Vento")
    st.write("Desde aquele dia, ele ficou conhecido como Menino Vento.")
    st.write("Nao porque corria rapido, mas porque levava todos com ele. FIM.")

st.markdown("---")
st.write("Fim - Obrigado por ler!")