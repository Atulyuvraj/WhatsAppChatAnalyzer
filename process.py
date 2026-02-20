import re
import pandas as pd

def process(data):
    data=data.replace("]","")
    data=data.replace("[","")
    pattern = r"\d{1,2}/\d{1,2}/\d{1,2},\s\d{1,2}:\d{1,2}:\d{1,2}\s[AP]M\s"
    msg=re.split(pattern,data)[1:]
    date=re.findall(pattern,data)

    def sep(msg):
        L=[]
        for i in msg:
            u=i.split(":")[0]
            L.append(u)
        return L
    
    def sep2(msg):
        L=[]
        for i in msg:
            u=i.split(":")[1]
            L.append(u)
        return L
    
    user=sep(msg)
    msg=sep2(msg)
    
    df=pd.DataFrame({"user":user,"message":msg,"dates":date})
    df["dates"]=pd.to_datetime(df["dates"])
    df["year"]=df["dates"].dt.year
    df["month"]=df["dates"].dt.month_name()
    df["day"]=df["dates"].dt.day
    df["hour"]=df["dates"].dt.hour
    df["minute"]=df["dates"].dt.minute

    return df