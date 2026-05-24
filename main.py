import streamlit as st
import pandas as pd
import plotly.express as px

st.title("In search for happiness")
option1=st.selectbox("Select data for the X-axis",
                    ("gdp","happiness","generosity"))
option2=st.selectbox("Select data for the Y-axis",
                    ("gdp","happiness","generosity"))
st.subheader(f"{option1} and {option2}")

df=pd.read_csv("happy.csv")

match option1:
    case "gdp":
        o1=df["gdp"]
    case "happiness":
        o1=df["happiness"]
    case "generosity":
        o1=df["generosity"]
match option2:
    case "gdp":
        o2 = df["gdp"]
    case "happiness":
        o2 = df["happiness"]
    case "generosity":
        o2 = df["generosity"]

figure=px.scatter(x=o1,y=o2, labels={"x":option1,"y":option2})

st.plotly_chart(figure)



