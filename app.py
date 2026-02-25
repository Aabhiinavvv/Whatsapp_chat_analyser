import streamlit as st

import preprocessor,helper

st.sidebar.title("WHATSAPP CHAT ANALYSER ")

uploaded_file = st.sidebar.file_uploader("Upload Your File")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()

    data = bytes_data = bytes_data.decode("utf-8")
    df =preprocessor.preprocess(data)

    st.dataframe(df)

    user_list = df['user'].unique().tolist()
    user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0,'OVERALL')

    selected_user = st.sidebar.selectbox('SHOW ANALYSIS WTR',user_list)

    if st.sidebar.button("SHOW ANALYSIS"):

        num_messages,words,num_media_messages = helper.fetch_stats(selected_user,df)

        col1, col2 , col3, col4 = st.columns(4)
        with col1:
            st.header("Total Messsages")

            st.title(num_messages)

        with col2:
            st.header("Total Words")

            st.title(words)

        with col3:
            st.header("Total Shared Media")

            st.title(num_media_messages)





