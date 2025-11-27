import streamlit as st
import pandas as pd
from matplotlib import pyplot as plt
import google.generativeai as genai

st.title("Hey,Good Morning ")
st.text("WELCOME TO MY DASHBOARD")
st.balloons()
st.link_button('Google',"https://github.com/")
st.set_page_config(layout="wide")


st.header("lorem ipsum dolor sit amet lorem ipsum dolor sit amet lorem ipsum lorem ipsum")
st.write("you can write",10)

name = st.text_input("enter your name")
age = st.number_input("enter your age")
st.write("your name is ",name,"Your age is ",age)

st.selectbox("Enter Your Course :", ["BTECH", "BCA", "MCA", "BA"])
if st.button("Click me"):
    st.success("Clicked button ")
file = st.file_uploader("Upload your file")
if file:
    content = file.read()
    st.write("file uploaded Successfully !!!!!")

data = {"Name" :["Aryan","Anikt","Stuti","Samriddhi"], "Marks":[10,20,30,50]}
df = pd.DataFrame(data)
st.dataframe(df)

data = pd.DataFrame({
    "Name":["Aryan","Anikt","Stuti","Samriddhi"],
    "Marks":[10,20,30,50]
})

st.bar_chart(data)
subject = ["python","DSA","java"]
marks = [20, 15, 19]

fig, ax = plt.subplots()
ax.pie(marks,labels=subject,autopct= '%f')
st.pyplot(fig)

# chatbot ai gemini

key = "AIzaSyA_PvolJx3XReEoy0C22cpXhIaoX35tG2w"
print(key)

genai.configure(api_key=key)
model = genai.GenerativeModel("gemini-2.5-flash")
while True:
    user = st.text_input("Enter you want to search or type exit to close ")
    if user == "exit":
        break
    response = model.generate_content(user)
    print("bot :",response.text)




