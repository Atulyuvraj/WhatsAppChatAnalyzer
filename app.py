import streamlit as st
import process,helper
import matplotlib.pyplot as plt
import pandas as pd

st.sidebar.title("Whattapp Chat Analyser")

uploaded_file=st.sidebar.file_uploader("choose a file")
if uploaded_file is not None:
    bytes_data=uploaded_file.getvalue()
    data=bytes_data.decode("utf-8")
    df=process.process(data)

    st.dataframe(df)

    user_list=sorted(df["user"].unique())
    user_list.insert(0,"Overall")

    selected_user=st.sidebar.selectbox("List OF All Users",
                 (user_list))
    
    if st.sidebar.button("Show Analysis"):

        col1,col2,col3,col4=st.columns(4)
        num,words,img,list=helper.fetch_stat(selected_user,df)

        with col1:
            
            st.header("TOtal number of msgs")
            
            st.text(num)
        num=helper.fetch_stat(selected_user,df)
        st.title(num)
        
        with col2:
            st.title("Total number of words")
            st.text(words)

        with col3:
            st.title("Number of images")
            st.text(img)

        with col4:
            st.title("Number of links")
            st.text(list)

        if selected_user=="Overall":
            x,df2=helper.user(selected_user,df)
            fig,ax=plt.subplots()
            col1,col2=st.columns(2)

            with col1:
                ax.bar(x.index,x.values,color="red")
                st.pyplot(fig)

            with col2:
                st.dataframe(df2)
        
        if selected_user=="Overall":
            df_wc=helper.createWC(selected_user,df)
            fig,ax=plt.subplots()
            ax.imshow(df_wc)
            st.pyplot(fig)        
        
                
        if selected_user=="Overall":
            comwords=helper.mostCommon(df)
            df3=pd.DataFrame(comwords,columns=["Words","Values"])
            st.dataframe(df3)



            emo=helper.Emoji(df)
            df4=pd.DataFrame(emo,columns=["Emoji","Counts"])
            st.dataframe(df4)

            fig, ax=plt.subplots()
            ax.pie(df4["Counts"],labels=df4["Emoji"],autopct="%0.2f%%",textprops={"fontsize":14})
            st.pyplot(fig)