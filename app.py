import streamlit as st

import preprocessor,helper
import matplotlib.pyplot as plt

from helper import most_common_words, daily_timeline

st.sidebar.title("WHATSAPP CHAT ANALYSER ")

uploaded_file = st.sidebar.file_uploader("Upload Your File")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()

    data = bytes_data = bytes_data.decode("utf-8")
    df =preprocessor.preprocess(data)

    #st.dataframe(df)

    user_list = df['user'].unique().tolist()
    user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0,'OVERALL')

    selected_user = st.sidebar.selectbox('SHOW ANALYSIS WTR',user_list)

    if st.sidebar.button("SHOW ANALYSIS"):

        num_messages,words,num_media_messages,num_links = helper.fetch_stats(selected_user,df)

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


        with col4:
            st.header("Total Shared Links")

            st.title(num_links)

        if selected_user == "OVERALL":
            st.title("Most Busy User")
            x ,new_df= helper.most_busy_users(df)
            fig ,ax = plt.subplots()

            col1, col2 = st.columns(2)

            with col1:
                ax.bar(x.index, x.values,color = 'red')
                plt.xticks(rotation='vertical')
                st.pyplot(fig)


            with col2:
                st.dataframe(new_df)


        st.title("Wordcloud")
        df_wc= helper.create_wordcloud(selected_user, df)
        fig,ax= plt.subplots()
        plt.imshow(df_wc)
        st.pyplot(fig)


        most_common_df = helper.most_common_words(selected_user,df)

        fig, ax = plt.subplots()
        ax.bar(most_common_df[0], most_common_df[1])
        plt.xticks(rotation = 'vertical')
        plt.title("Most Common Words")
        st.pyplot(fig)

        emoji_df = helper.emoji_helper(selected_user, df)
        st.title("Emoji Analysis")

        col1,col2 = st.columns(2)
        with col1:
            st.dataframe(emoji_df)

        with col2:
            fig,ax = plt.subplots()
            ax.pie(
                emoji_df['count'].head(5),
                labels=emoji_df['emoji'].head(5),
                autopct="%0.2f"
            )
            st.pyplot(fig)

        st.dataframe(emoji_df)

        st.title("Monthly Timeline")

        timeline  = helper.monthly_timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(timeline['time'], timeline['message'])
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        st.title("Daily Timeline")

        daily_timeline = helper.daily_timeline(selected_user, df)
        fig, ax = plt.subplots()

        ax.plot(daily_timeline['only_date'], daily_timeline['message'], color='black')
        plt.xticks(rotation='vertical')

        st.pyplot(fig)


    st.title("Activity Map")
    col1,col2  = st.columns(2)
    with col1:
        st.header("Most Busy Day")
        busy_day = helper.week_activity_map(selected_user, df)
        fig,ax = plt.subplots()
        ax.bar(busy_day.index,busy_day.values)
        st.pyplot(fig)

    with col2:
        st.header("Most Busy Month")
        busy_month =helper.monthly_activity_map(selected_user, df)
        fig,ax = plt.subplots()
        ax.bar(busy_month.index,busy_month.values,color = 'orange')
        plt.xticks(rotation = 'vertical')
        st.pyplot(fig)



