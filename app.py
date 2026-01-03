import streamlit as st
from datetime import date 
import requests
st.title("Student Form")
name = st.text_input("Name:")
gender=st.radio("Gender:",["Male","Female"])
dob=st.date_input("DOB:", min_value=date(1990,1,1), max_value=date.today())
college=st.selectbox("College:",["","AAGAC","MGR","TACW","TVN-GASC"])
lang_Known=st.multiselect("Language You Known:",
                         ["Tamil","English","Hindi"])
havelap=st.checkbox("Do you Have Laptop:")
if st.button("re check"):
    st.write(f"Your Name: {name}")
    st.write(f"Gendger: {gender}")
    st.write(f"Date of Birth: {dob}")
    st.write(f"Your College: {college}")
    st.write(f"Language You Known: {lang_Known}")
    st.write(f"Laptap: {havelap}")
if st.checkbox("correct"):
    if st.button("Submit"):
        data={
            "name": name,
            "gender":gender,
            "dob":dob.strftime("%Y-%m-%d"),
            "college":college,
            "langknown":lang_Known,
            "havelap":havelap
        }
        
        response=requests.post(
            "http://127.0.0.1:5000/getData", json=data
        )
        #st.write(data)
        if response.status_code==200:
            st.success(response.json()["msg"])
        else:
            st.error("error")
        