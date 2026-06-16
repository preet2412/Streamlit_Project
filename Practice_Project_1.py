import datetime
from email.policy import default
import time
import pandas as pd
import pypdf
import streamlit as st

st.set_page_config(page_title="Assignment")

name=st.text_input("Enter your name:",placeholder="enter Name:")
if 'time' not in st.session_state:
    st.session_state['time']=0
if st.session_state['time']==0:
    st.toast("Successfully Launch To the Portal",icon='🙏')
    st.session_state['time']=1
st.time_input("Enter your current time :",datetime.time(0,0,0))
age=st.number_input("enter you age :",max_value=100,min_value=18,step=5,value=18)
st.markdown(f'***WELCOME {name} {datetime.datetime.now().strftime("%d-%m-%y,%H:%M")} and you are {age} old***')

st.title("This is Assingment")
st.header("Hello this small Desription !!")
st.subheader("this is SubHeader")
sd=st.sidebar
sd.radio("User Level :",options=['Beginner','Intermediate','Advanced'],key="Radio")
sd.selectbox("Target Continent :",options=['Africa',
'Asia',
'Europe',
'North America',
'South America',
'Australia'],key="select")
sd.multiselect("Interests :",options=['Tech',
'Finance',
'Travel',
'Food'],key="multiselect")
sd.checkbox("Accept all terms and condition !",key="checkbox")
if sd.button("Submit",use_container_width=True):
    if st.session_state['Radio'] is None or  st.session_state['select'] is None or len(st.session_state['multiselect']) ==0 or st.session_state['checkbox']==False:
        st.toast("⚠️  Please select all options")
        sd.warning("⚠️ Pls SELECT OPTIONS/FILEDS")
    else:
        st.toast("✅  Succesfully Submit")
        sd.success("✅  Submiteed")
sd.header("NEED  HELP ?")
txt=sd.text_area("Enter your problem in more than 10 character:",height=5)
c3,c4=sd.columns(2)
p=c3.chat_input("ENter you requet With Recipt pls ",accept_file="multiple")
file=c4.file_uploader("Enter your Recipt")
if sd.button("Submit Your Tickit",use_container_width=True):
     if (txt or p or file)is not None and len(txt)>10:
        st.toast(f"✅ Your Porblme is :\n{txt} and uplodaed file is {file.name}")
        pdf=pypdf.PdfReader(file)
        sd.write(pdf.pages[0].extract_text())

     else:
          sd.error("⚠️ Give all information pls ")
          st.toast(" ⚠️ Fill all required info pls !!")

c1,c2=st.columns(2)
c1.slider("Investment Budget",max_value=10000,min_value=0 ,value=100,step=100,key="budget")
c2.date_input("Project Start Date :",value=datetime.date.today(),key='date' )

mockdata={
    'Date':['10-jun','11-july','15-april','30-may','11-sept','24-dec'],
    'Category':['mobile','laptop','tv','remote','car','bike'],
    'Amount':[1200,200,1300,1000,2000,1022],
    'Status':[True,True,False,False,True,False],
    'Growth':[1.5,0.98,2.0,3.0,0.6,0.9],
    'continent':['Africa',
                'Asia',
                'Europe',
                'North America',
                'South America',
                'Australia']
}
st.write("")
st.write("")
df=pd.DataFrame(mockdata)
st.line_chart(df,x="Category",y="Amount")
st.bar_chart(df,x="Category",y="Amount")
st.write(df[df['continent']==st.session_state['select']])
if st.button("Process Report",use_container_width=True):
        if st.session_state['budget']==0:
             st.error('Please select a budget greater than 0')
             st.warning("You can Slect Budget from Slider: ")
        else :
            p=st.progress(0,"Loading ...")
            for i in range(0,100):
                 time.sleep(0.01)
                 p.progress(i+1,"Loading...")
            daily_budget=st.session_state['budget']/30
            st.success(f"User wants to travel to {st.session_state['select']} starting {st.session_state['date'] } and daily budget is :{round(daily_budget,2)}")
            st.balloons()
with st.expander("How use my app"):
     st.write('''
Sidebar se level select kare
              
Continent select kare
              
Interests select kare
              
Budget choose kare
              
Start date choose kare
              
Filtered data dekhe
              
Process Report button dabaye
              
Daily budget + summary + balloons dekhe

''')


