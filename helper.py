from urlextract import URLExtract
from wordcloud import WordCloud
from collections import Counter
import emoji
import pandas as pd

extract=URLExtract()

def fetch_stat(selected_user,df):
    if selected_user=="Overall":
        L=[]
        for msg in df["message"]:
            L.extend(extract.find_urls(msg))
                    
        img=df[df["message"].str.contains("image omitted",case=False,na=False)].shape[0]
        num=df.shape[0]
        words=[]
        for msg in df["message"]:
            words.extend(msg.split())
        return num,len(words),img,len(L)
    
    else:
        new_df=df[df["user"]==selected_user]
        num=new_df.shape[0]
        words=[]
        L=[]
        for msg in new_df["message"]:
            words.extend(msg.split())
        for msg in new_df["message"]:
            L.extend(extract.find_urls(msg))
        img=new_df[new_df
                   ["message"].str.contains("image omitted",case=False,na=False)].shape[0]
        return num,len(words),img,len(L)
        
def user(selected_user,df):
    if selected_user=="Overall":
    
        x=df["user"].value_counts()
        df=round((df["user"].value_counts()/df.shape[0])*100,2).reset_index().rename(columns={"count":"percent"})
        return x ,df 

def createWC(selected_user,df):
     if selected_user=="Overall":
          wc=WordCloud(width=500,height=500,min_font_size=10,background_color="white")
          text=" ".join(df["message"])
          df_wc=wc.generate(text)
          return df_wc           
     
def mostCommon(df):
    
        temp_df=df[df["message"]!="image omitted"]
        words=[]
        for msg in temp_df["message"]:
            words.extend(msg.split())
        w=Counter(words).most_common(20)
        return w

def Emoji(df):
    emo=[]
    for msg in df["message"]:
        emo.extend([c for c in msg.split() if c in emoji.EMOJI_DATA])
    emo_df=Counter(emo).most_common(10)
    
    
    return emo_df