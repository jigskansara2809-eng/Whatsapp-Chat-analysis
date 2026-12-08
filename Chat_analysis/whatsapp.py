
import streamlit as st
import preprocessor

import helper
import matplotlib.pyplot as plt
import seaborn as sns




st.sidebar.title('WhatsApp_chat_Analysis')

uploaded_file = st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocessor.preprocess(data)


    st.dataframe(df)

    # fetch unique users

    userlist = df["user"].unique().tolist()
    userlist.remove("Group notification")
    userlist.sort()
    userlist.insert(0,"Overall")
    selected_user = st.sidebar.selectbox('Show Analysis with respect to', userlist)

    if st.sidebar.button("Show Analysis"):
        num_messages,words, num_media_messages,links = helper.fetch_stats(selected_user,df)
        st.title("Top statistics of whatsapp Chats")
        col1, col2, col3, col4 = st.columns(4)
        with (col1):
            st.header("Total Messages")
            st.title(num_messages)
        with (col2):
            st.header("Total Words")
            st.title(words)
        with (col3):
            st.header("Media Shared")
            st.title(num_media_messages)
        with (col4):
            st.header("Links Shared")
            st.title(links)


    if selected_user == "Overall":
        st.title("Most Busy Users")
        x, new_df = helper.most_busy_user(df)
        fig, ax = plt.subplots()

        col1, col2 = st.columns(2)

        with (col1):
            ax.bar(x.index, x.values, color = "red")
            st.pyplot(fig)
        with (col2):
            st.dataframe(new_df)

    st.title("Most common words")
    most_common_df = helper.most_common_words(selected_user, df)


    st.dataframe(most_common_df)

    fig, ax = plt.subplots()
    ax.bar(most_common_df["Word"], most_common_df["Count"], color = "orange")
    plt.xticks(rotation=90)
    plt.title("Most Common Words")
    st.pyplot(fig)

    emoji_df = helper.emoji_helper(selected_user, df)
    st.title("Emojis Analysis")
    col1, col2  = st.columns(2)

    with col1:
        st.dataframe(emoji_df)
    with col2:
        fig, ax = plt.subplots()
        ax.pie(emoji_df["Count"].head(), labels=emoji_df["Emojis"].head(),autopct = "%0.2f")
        plt.title("Top 5 highest emojis")
        st.pyplot(fig)

    st.title("Monthly timeline Analysis")


    timeline = helper.monthly_timeline(selected_user, df)

    fig, ax = plt.subplots()
    ax.plot(timeline["Time"], timeline["messages"])
    st.pyplot(fig)

    st.title("Daily time analysis")
    daily_timeline = helper.daily_timeline(selected_user, df)
    fig, ax = plt.subplots()
    plt.figure(figsize=(18, 15))

    ax.plot(daily_timeline["only_date"], daily_timeline["messages"], color = "green")
    plt.xticks(rotation="vertical")

    st.pyplot(fig)

    st.title("Activity Map")
    col1, col2 = st.columns(2)

    with col1:
        st.header("Most busy Day")
        busy_day = helper.week_activity_map(selected_user, df)
        fig, ax = plt.subplots()

        ax.bar(busy_day.index, busy_day.values, color = "purple")
        st.pyplot(fig)

    with col2:
        st.header("Most busy Month")
        busy_month = helper.month_activity_map(selected_user, df)

        fig,ax = plt.subplots()
        ax.bar(busy_month.index, busy_month.values, color = "blue")
        st.pyplot(fig)

    st.title("Online activity map")
    user_heatmap = helper.activity_heatmap(selected_user, df)
    fig,ax = plt.subplots()
    ax = sns.heatmap(user_heatmap)
    st.pyplot(fig)













































