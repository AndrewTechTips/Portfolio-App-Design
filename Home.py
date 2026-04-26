import streamlit as st
import pandas

st.set_page_config(page_title="Condrea Andrei Portfolio", layout="wide")

col1, col2 = st.columns(2)

with col1:
    st.image("assets/photo.png")

with col2:
    st.title("Condrea Andrei")
    content = """
    Hi, I'm Condrea Andrei! I am a passionate Computer Science and Mathematics student at Ovidius University of Constanta, Romania. 
    With a solid foundation in both backend development (Java, C) and web technologies (JavaScript, HTML), I enjoy bridging the gap between robust logic and interactive user experiences. 
    
    Lately, my focus has shifted heavily towards Python. I absolutely love its versatility and I am eager to build my career around it. Whether I'm on the sports field or writing code, my mindset remains the same: I thrive on tackling new challenges, adapting quickly to emerging technologies, and constantly pushing my own boundaries to learn something new.
    """
    st.info(content)

content2 = """
Below you can find some of the projects I've been working on. Feel free to explore my code and reach out if you'd like to collaborate!
"""
st.write(content2)

col3, empty_col, col4 = st.columns([1.5, 0.5, 1.5])

df = pandas.read_csv("data.csv", sep=";")
middle = len(df) // 2

with col3:
    for index, row in df[:middle].iterrows():
        st.header(row["title"])
        st.write(row["description"])
        st.image("assets/" + row["image"])
        st.write(f"[Source Code]({row['url']})")


with col4:
    for index, row in df[middle:].iterrows():
        st.header(row["title"])
        st.write(row["description"])
        st.image("assets/" + row["image"])
        st.write(f"[Source Code]({row['url']})")
