import streamlit as st
st.set_page_config(page_title="Menino Vento - Por Kennedy Frota", page_icon="🍃")
st.title("🍃 Menino Vento")
st.subheader("Por Kennedy Frota")
st.markdown("---")

capitulos = {
"Dedicatória": """Dedico esse livro aos meus pais, que em um ato primordial de amor me deram a energia da vida, liberada em consonância e harmonia das notas silenciosas do universo da criação. Obrigado!""",
"Prefácio": """Um adolescente andarilho de rua pelo mundo que vive de forma atemporal sem entender como nasceu. Não conhece seus pais e sua primeira lembrança de sua infância é quando abre os olhos ver suas mãos pequenas espalmadas na grama e visualiza uma pequena rosa branca e ao tentar pegá-la é interrompido por um relâmpago e ensurdecedor trovão, uma divina interferência para não colher a mesma.""",
"Capítulo I": """COLA AQUI O TEXTO COMPLETO DO CAPÍTULO I QUE TU ME MANDOU""",
"Capítulo II": """COLA AQUI O TEXTO COMPLETO DO CAPÍTULO II""",
"Capítulo III": """COLA AQUI O TEXTO COMPLETO DO CAPÍTULO III""",
"Capítulo IV": """COLA AQUI O TEXTO COMPLETO DO CAPÍTULO IV""",
"Capítulo V": """COLA AQUI O TEXTO COMPLETO DO CAPÍTULO V""",
"Capítulo VI": """COLA AQUI O TEXTO COMPLETO DO CAPÍTULO VI - O SONHO""",
"Capítulo VII": """COLA AQUI O TEXTO COMPLETO DO CAPÍTULO VII - UM DIA DIFERENTE""",
"Capítulo VIII": """COLA AQUI O TEXTO COMPLETO DO CAPÍTULO VIII - NOS BRAÇOS DA MÃE / HOTEL""",
"Capítulo IX": """COLA AQUI O TEXTO COMPLETO DO CAPÍTULO IX - SR. EDWARD ATORF / ITÁLIA""",
"Capítulo X": """COLA AQUI O TEXTO COMPLETO DO CAPÍTULO X - BERLIM / LONGEVIDADE""",
}

escolha = st.selectbox("Escolha o que quer ler:", list(capitulos.keys()))
st.markdown(f"## {escolha}")
st.write(capitulos[escolha])
st.markdown("---")
st.markdown("**Fim** 🌹")