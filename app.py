import streamlit as st

st.title("Meu primeiro programa Streamlit ")
st.subheader("Calculadora IMC ")

altura = st.number_input("Digite a sua altura: ", min_value = 0.0)
peso = st.number_input("Digite o seu peso: ", min_value = 0.0)

if st.button("Calcular"):
    imc = peso / altura ** 2

    st.success(f"Seu imc é: {imc: .2f}")
    if imc < 18.5:
        st.image("https://tse3.mm.bing.net/th/id/OIP.pRmXmKrpFNXxiTfruzPfHAHaNK?rs=1&pid=ImgDetMain&o=7&rm=3")
        st.error("Abaixo do peso.")
    elif imc < 24.9:
        st.image("https://i.pinimg.com/736x/18/ae/1e/18ae1e62009120cd1327556cadbdb27b.jpg")
        st.error("Peso normal.")
    elif imc < 29.9:
        st.image("https://s2.glbimg.com/u-fLK6MCsYwlM7crjpeFOWZWVoY=/e.glbimg.com/og/ed/f/original/2014/06/17/928561_804155226270159_520024963_n.jpg")
        st.error("Sobrepeso.")
    elif imc < 34.9:
        st.image("https://i.pinimg.com/1200x/5c/31/b2/5c31b26e15cb17ba61b237ac26f3aaa4.jpg")
        st.error("Pacote básico premium.")
    elif imc < 39.9:
        st.image("https://i.pinimg.com/736x/ff/43/cc/ff43cc790e61b7cff690188cfa39e357.jpg")
        st.error("Versão robusta do original.")
    else:
        st.image("https://i.pinimg.com/736x/6e/d1/30/6ed13023ce0ed9a96f413cde1c31c28e.jpg")
        st.error("Boss final desbloqueado.")