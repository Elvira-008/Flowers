import streamlit as st
import requests

api_url = 'http://127.0.0.1:8000/Flower'

st.title('Flower')
st.header('Загрузить изображение, и модель попробует ее распознать')
file = st.file_uploader('Выберите изображение', type=['jfif', 'png', 'jpg', 'jpeg', 'svg'])

class_name = ['daisy', 'dandelion', 'rose', 'sunflower', 'tulip']

if file is not None:
    st.image(file, caption='Загруженное изображение', width=150)
    if st.button('Проверка'):
        try:
            files = {'file': file}
            response = requests.post(api_url, files=files, timeout=10)

            if response.status_code == 200:
                result = response.json()
                pred = result['Answer']

                st.success(f'Модель думает, что это: {pred}')

            else:
                st.error(f'Ошибка: {response.status_code}')

        except requests.exceptions.RequestException:
            st.error('Не удалось подключиться к API')