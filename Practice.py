import datetime
import time

from altair import FontStyle
import streamlit as st
st.set_page_config(page_title="Gen Ai APP")
st.markdown("""
<style>
.stApp{
    background-color: black;
}
</style>
""", unsafe_allow_html=True)
st.title("This is my first Aplication ")
st.header("this is my first app")
st.subheader("this is my second header")
st.caption("this is caption")
file=st.chat_input(placeholder="your chat",max_chars=20,accept_file="multiple")

if file:
    bar=st.progress(0,"wait")
    for i in range(0,100):
        time.sleep(0.005)
        bar.progress(i+1,"wait")
    else :
        st.write("Comleted")
        st.success("successful !!")

p=st.text_input("write you name :",placeholder="Enter Your Prompt")
# st.write(p)
if st.button("click me"):
    st.write(f"Button clicked and {p} ")
    # st.snow()
    st.balloons()
st.text_area("enter your prompt",height=20)
alaram=st.time_input("Enter Alaram",datetime.time(6,6,6))
st.write(f"you Alaram is :",alaram)
n=st.number_input("enter your age: ",min_value=18,max_value=100,step=3)
# st.write("youar age is :{n}")
st.slider(label="this is exmaple ",min_value=0,max_value=18,step=10,value=10)
st.radio("enter your Gender:",["Male","Female"])
st.selectbox("Give Your your food Preference :",["Gujarati","punjabi","south-Indian","Italian"])
st.multiselect("varify Food Ordere :",["Roti","Sabji","Rice"])
a=st.sidebar
a.title("Settings")
p=a.slider("Entre Your Experience :",min_value=0,max_value=20,step=2,value=5)
st.write(f"Your Experiecne is :{p}")
c1,c2=st.columns(2)
c1.write("table1")
emi=c1.text_input("ENter you emi:",placeholder="EMI")
c2.write("table2")
c2.write(f"EMI is :{emi}")
c2.date_input("enter you dob",datetime.date.today())
if a.markdown('<button style="font-size:15px;color:red;background-color:black;border-radius:30px;font-style:Roboto;border:2px solid red;padding:10px;">Log Out</button>',unsafe_allow_html=True):
    a.write("You Are Log Out !!")
a.checkbox("Accept Term and Condition",value=False,key="ch")
a.write(st.session_state["ch"])
file=st.file_uploader("Give your file",["PDF","TEXT",".ESV"],max_upload_size=1000)
st.markdown("1. Apple\n2. Mango\n3. Banana")
st.markdown("[google](https://google.comp)")
st.markdown('`print("hello world ")`')
st.markdown('# preet')
st.markdown('**Preet**')
st.markdown('*preet*')
st.markdown('- preet\n- patel\n- chetanbhai')
st.markdown('> 1. Apple\n > 2. Banana\n > 3. Mango')
st.markdown('`print("My name is Preet")`')
st.markdown('[Preet]("https://google.com")')
st.markdown('---')
st.markdown('hello')
st.markdown("""

<div style="background-color:white;color:purple;font-family:roboto;padding-left:10px;margin-top:100px;display: flex;
justify-content: center;
align-items: center;
gap: 10px;" >
            <span>
            <h1>MY NAME IS PREET</h1>
            <input type="text" placeholder="Enter your name"> </input>
            </span></div>

""",unsafe_allow_html=True)
st.markdown('---')

