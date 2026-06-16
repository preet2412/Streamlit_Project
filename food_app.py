from datetime import datetime

import streamlit as st
st.set_page_config(page_title="Food APP 🍔  🌮")
if 'greet' not in st.session_state:
    st.session_state['greet']=0
if 'login' not in st.session_state:
    st.session_state['login']=False
if 'password' not in st.session_state:
    st.session_state['password']=''
if 'user' not in st.session_state:
    st.session_state['user']=''
st.title("FOOD APP 🍔  🌮")
with st.form("FOOD_FORM"):
    sd=st.sidebar
    st.text_input('Enter Your Name:',placeholder="Enter Name",key='name')
    st.date_input("Enter BOD :",min_value=datetime(2000,1,1),max_value=datetime.today(),value=datetime.today(),key='dob')
    st.selectbox("Select Your City:",['Vadodara','Ananad','Ahemdabad','Surat'],key="city")
    st.radio("Enter Your Gender:",['Male','Female'],key='gender')
    st.selectbox("Enter Food Type",["Veg","Non Veg","Vegan"],key="food_type")
    st.multiselect("Select Food :",['Gujarati','Punjabi',"Italic",'Thai',"Japanies"],key="food")
    st.slider("Enter Your Budget :",min_value=0,max_value=10000,value=100,step=100,key="budget")
    st.text_area("Enter Comments",placeholder="Enter Comments",key="comments")
    if st.form_submit_button("Submit",use_container_width=True):
        if st.session_state['name']!='' and len(st.session_state['food'])!=0 and st.session_state['comments']!='' and st.session_state['budget']>0:
            st.toast("✅  Succesfully Submit")
            st.success("✅  Submiteed")
            st.write(f"""
    👦  Your name is: {st.session_state['name']}\n
    🚴  Your age is : {st.session_state['dob']}   \n           
    🏡  Your selected city is : {st.session_state['city']}\n
    💁  Your selected Gender is : {st.session_state['gender']}\n
    🍔  Your selected FOOD Type is : {st.session_state['food_type']}\n
    🌭  Your selected FOOD Cusine is : {st.session_state['food']} \n             
    💵  Your selected Budget is : {st.session_state['budget']}\n
    📝  Your comments is : {st.session_state['comments']}
    """)
        else:
            st.error("⚠️Pls Enter Required Detail")
            st.toast("⚠️Pls Enter Required Detail")
if st.button("Reset",use_container_width=True):
     pass




