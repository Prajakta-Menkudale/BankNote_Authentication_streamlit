import streamlit as st
import joblib 
import pandas as pd
import pickle
from PIL import Image
pickle_in=open('model.pkl','rb')
clf=pickle.load(pickle_in)
def welcome():
    return 'Welcome All'

def prediction_note_aythentication(variance,skewness,curtosis,entropy):
    prediction=clf.predict([[variance,skewness,curtosis,entropy]])
    print(prediction)
    return prediction

def main():
    st.title("Bank Authenticator")
    html_temp="""<div style=background-color:tomato;padding:10px>
    <h2 style="color:white;text-align:center;"> Streamlit Bank Authenticator ML App</h2></div>"""
    st.markdown(html_temp,unsafe_allow_html=True)
    variance=st.text_input("Variance")
    skewness=st.text_input("Skewnwss")
    curtosis=st.text_input("Curtosis")
    entropy=st.text_input("Entropy")
    result=""
    if st.button("predict"):
        try:
            variance=float(variance)
            skewness=float(skewness)
            curtosis=float(curtosis)
            entropy=float(entropy)
            
            result=prediction_note_aythentication(variance,skewness,curtosis,entropy)
            st.success(f"The output is {result}")
        except  ValueError:
            st.error("please enter valid numeric values")


    if st.button("About"):
        st.text("Lets Learn")
        st.text("Build with Streamlit")

if __name__ == "__main__":
    main()
