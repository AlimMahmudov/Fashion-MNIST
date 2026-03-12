import streamlit as st
import requests
from PIL import Image
import io

st.title("MNIST Fashion")

uploaded_file = st.file_uploader("Загрузи фото одежды", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, width=300)

    if st.button('Предсказать'):
        img_byte_arr = io.BytesIO()
        image.save(img_byte_arr, format='PNG')
        files = {'file': img_byte_arr.getvalue()}
        res = requests.post("http://127.0.0.1:8000/predict/", files=files)

        if res.status_code == 200:
            data = res.json()
            st.success(f"Результат: {data['name']}")
        else:
            st.error("Ошибка сервера")