import streamlit as st

from .service import GetSubtitles

st.title('Smart Video Insector', text_alignment='center')

get_subtitles = GetSubtitles()

url = st.text_input(label='Enter the video url')
lang = st.text_input(label='Enter language code', value='en')

if url and lang:
    btn = st.button('Start parsing')

    if btn:
        subtitles = get_subtitles.get_subtitles(url, [lang])

        tab1, tabs2 = st.tabs(['Subtitles', 'Metadata'])

        with tab1:
            st.header('Subtitles')
            st.write(subtitles)

    