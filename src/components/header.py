
import streamlit as st
import base64

def header_home():

    
    with open("assets/Yellow Graduate Icon.png", "rb") as image_file:
        logo_base64 = base64.b64encode(image_file.read()).decode()

    st.markdown("""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px; margin-top:30px">
            <img src="data:image/png;base64,{}" style="height:100px;" />
            <h1 style="text-align:center; color:#E0E3FF">SNAP<br/>CLASS</h1>
        </div>
    """.format(logo_base64), unsafe_allow_html=True)
