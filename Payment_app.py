import datetime
from logging import warning
from os import error
import time
from turtle import title
from click import style
import pandas as pd
from pandas import DataFrame
import pypdf
import streamlit as st
st.set_page_config(page_title="Payment_App")


if 'greet' not in st.session_state:
    st.session_state['greet']=0
if st.session_state['greet']==0:
    st.toast("Successfully Launch To the Portal ✅ ",icon='🙏')
    st.session_state['greet']=1
st.title("Easy and Fast Way To Do payment")
st.selectbox("Enter Method of Paymets",["UPI","Credit Card","Net Banking","UPI ID","Cash On Delivery"],key="pm")
a=st.sidebar    
if "name10" not in st.session_state:
    st.session_state["name10"] = ""
if 'logout' not in st.session_state:
    st.session_state['logout']=True
if a.button('Login') and  st.session_state['logout']==True:
    a.text_input("Enter name:",placeholder="enter you name pls :",key='name10')
    st.session_state['logout']=False
c5,c6=a.columns(2)
c5.markdown("""
<h2 style="color:red; text-align:center;">
    Welcome !! ,
</h2>
""", unsafe_allow_html=True)
c6.header(st.session_state['name10'])
a.header(datetime.datetime.now().strftime("%d-%m-%Y  , %H:%M"))
if "a1" not in st.session_state:    
    st.session_state.a1=False
c3,c4=a.columns(2)
c3.text_area("",height=7,placeholder="Enter Your Problem",key='pr')
c4.write("")
c4.write("")
if c4.button("Submit",use_container_width=True):
    if st.session_state['pr']!='':
        c3.success("Submited !!") 
    else:
        c3.error("⚠️Enter pls Valid Item")
if a.button("Log Out",use_container_width=True):
    if st.session_state['logout']==False:
        st.session_state['logout']=True
        a.snow()
        st.toast(" ✅Logout out")
        a.success("✅Successfully LOG OUT")
    else:
        st.toast("⚠️Alredy Log out")
        a.error("⚠️Alredy Log out")
    

a.image("/Users/patelpreet/Desktop/Internship/money.png",width=200)
a.chat_input("Enter Your Feedback",max_chars=100,accept_file="multiple",key='q1')
file=a.file_uploader("Uplode Reciept",["PDF",".CSV","TEXT"],max_upload_size=10,key='q2')
if file:
    a.success(f"Successfully uploaded {file.name}")
a.date_input("Enter your DOB",datetime.date.today(),key='q3')
a.time_input("Enter Time",datetime.time(1,1,1),key='q4')
a.slider("Rate Your Experience",min_value=0,max_value=5,step=2,value=2,key='q5')
a.radio("Selct Your Gender",["Male","Female"],key='q6')
a.checkbox("Accept Term and Condition",value=False,key='q7')
if a.button("Update Profile",use_container_width=True):
    if st.session_state['q1']!=''and st.session_state['q2']!=None and st.session_state['q7']!=False :
        a.success(" ✅Successfully Updated ")
        st.toast(" ✅Successfully Updated ")
        a.snow()
    else:
        a.error("⚠️PLS Enter valid Credentials !! ")  
        st.toast("⚠️ PLS Enter valid Credentials !! ") 
c1,c2=st.columns(2)
if st.session_state['pm'] != None:
    a=st.progress(0,"loading...")
    for i in range(0,100):
        time.sleep(0.001)
        a.progress(i+1,"loading..") 
    amount= st.number_input("Enter Amount ( Amount > 0) :",max_value=100000,min_value=0,key='bal',placeholder="enter vlaue greater than 0")
    match st.session_state['pm']:
        case "UPI":
            c1.header("UPI")
            c2.image("/Users/patelpreet/Desktop/Internship/download.png","upi",use_container_width=True)
            if st.button("Pay"):
                if(st.session_state['bal']>0):
                    st.success(f"✅Payment Successful of {amount}!")
                    st.toast(f"✅Payment Successful! of {amount }")
                    st.image("/Users/patelpreet/Desktop/Internship/download copy.png","suceess !!!")
                    st.balloons()
                else:
                    st.error("⚠️PLS Enter valid Credentials !! ")  
                    st.toast("⚠️ PLS Enter valid Credentials !! ") 
        case "Credit Card":
            c1.header("Credit Card")
            c2.image("/Users/patelpreet/Desktop/Internship/mastercard.png","CreditCard",use_container_width=True)
            c2.image("/Users/patelpreet/Desktop/Internship/visa.png","CreditCard",use_container_width=True)
            st.text_input("Enter Name: ",placeholder="Capital Latter",key="name")
            st.text_input("Enter IFFC Code :",placeholder="As per Card",key="code")
            if st.button("Pay"):
                if(st.session_state['bal']>0 and st.session_state['name']!='' and  st.session_state['code']!=''):
                    st.success(f"✅Payment Successful! for {st.session_state['name']} and Amount is {amount} ")
                    st.toast(f"✅Payment Successful! for {st.session_state['name']} and Amount is {amount}")
                    st.image("/Users/patelpreet/Desktop/Internship/download copy.png","suceess !!!")
                    st.balloons()
                else:
                    st.error("⚠️PLS Enter valid Credentials !! ")  
                    st.toast("⚠️ PLS Enter valid Credentials !! ") 
        case "Net Banking":
            c1.header("Net Banking")
            c2.image("/Users/patelpreet/Desktop/Internship/rupay.png","NetBanking",use_container_width=True)
            st.text_input("Enter Name: ",placeholder="Capital Latter",key='name1')
            st.text_input("Enter IFSC Code :",placeholder="As per Card",key='code1')
            if st.button("Pay"):
                if(st.session_state['bal']>0 and st.session_state['name1']!='' and  st.session_state['code1']!=''):
                    st.success(f"✅Payment Successful! for {st.session_state['name1']} and amount is {amount} ")
                    st.toast(f"✅Payment Successful! for {st.session_state['name1']} and amount is {amount} ")
                    st.image("/Users/patelpreet/Desktop/Internship/download copy.png","suceess !!!")
                    st.balloons()
                else:
                    st.error("⚠️PLS Enter valid Credentials !! ")  
                    st.toast("⚠️ PLS Enter valid Credentials !! ")             
        case "UPI ID":
            c1.header("UPI ID")
            c2.image("/Users/patelpreet/Desktop/Internship/upi.png","upi",use_container_width=True)
            st.text_input("Enter Pls Valid UPI ID :",placeholder="Must be True",key='name2')   
            if st.button("Pay"):
                if(st.session_state['bal']>0 and st.session_state['name2']!='' ):
                    st.success(f"✅Payment Successful! for UPI ID : {st.session_state['name2']} and amount is {amount} ")
                    st.toast(f"✅Payment Successful! for UPI ID : {st.session_state['name2']} and amount is {amount} ")
                    st.image("/Users/patelpreet/Desktop/Internship/download copy.png","suceess !!!")
                    st.balloons()
                else:
                    st.error("⚠️PLS Enter valid Credentials !! ")  
                    st.toast("⚠️ PLS Enter valid Credentials !! ")             
        case "Cash On Delivery":
            c1.header("Cash On Delivery")
            c2.image("/Users/patelpreet/Desktop/Internship/cod.png","upi",use_container_width=True)
            st.text_input("Enter Pls Valid Address:",placeholder="Must be True",key='name3')
            st.text_input("Enter Pls Your Name :",placeholder="Must be True",key='code3')
            if st.button("Pay"):
                if( st.session_state['name3']!='' and  st.session_state['code3']!=''):
                    st.success(f"✅Payment Successful! for name is  {st.session_state['code3']} and Address:{st.session_state['name3']} amount is {amount} ")
                    st.toast(f"✅Payment Successful! for name is  {st.session_state['code3']} and Address:{st.session_state['name3']} amount is {amount} ")
                    st.image("/Users/patelpreet/Desktop/Internship/download copy.png","suceess !!!")
                    st.balloons()
                else:
                    st.error("⚠️PLS Enter valid Credentials !! ")  
                    st.toast("⚠️ PLS Enter valid Credentials !! ") 


st.image("/Users/patelpreet/Desktop/Internship/payment.jpg",use_container_width=True)
with st.expander("How to make Tea"):
    st.write("""
1.add water
             
2.take tea powder
             
3.take milk 
             
4.Ready Your Tea
             """)
message=st.audio_input("Enter Your Trouble :")
if message:
    st.success("has Somthing")
    st.audio(message)
else:
    st.error("Failed to Load")
    st.warning("Pls Not Has Anything")
    st.info("ENter Some Info pls ")

# st.exception(Exception("no eroror"))
c5,c6=st.columns(2)
with c5:
    st.header("This is c2")
    e=st.expander("This is how to Use My App")
    e.write("""
    1.Login
            
    2.Select Method

    3.Pay
    """) 
with c6:
    st.header("This is c2")
    with st.expander("This is WITH"):
        st.write("""
    1.Login
            
    2.Select Method

    3.Pay
    """) 
if st.button("Toast"):
    st.toast("Update SUccessfully",icon=":material/thumb_up:")  
st.code("""
print("heelo world)
""",language="python")
st.markdown("""
1. preet
            
2.  patel
            
["google"]("www.https://google.com")
 > <www.https://google.com>         
""")
# df=pd.read_csv("data.csv")
# st.line_chart('x','y',df['year'])

df=pd.DataFrame({"name":["preer","deep"],"college":["bvm","ddu"],"price":["$100","$120"],"fee":[True,False]})
st.dataframe(df)
df=pd.DataFrame({"x":["jan","fab","mar"],"y":[20,11,42]})
st.line_chart(df,x="x",y="y")
st.bar_chart(df,x="x",y="y")
file=st.file_uploader("Enter YOur pdf",type="pdf")
if file is not None:
    pdf_reader=pypdf.PdfReader(file)
    text=pdf_reader.pages[0].extract_text()
    st.write("Success !!!")
    st.write(text)
