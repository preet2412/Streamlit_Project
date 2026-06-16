from ast import Pass
from socket import timeout
import time
from urllib import request, response
import pandas as py
import streamlit as st
import json
import requests as rq

st.set_page_config(page_title="Play_With_API")
if 'time' not in st.session_state:
    st.session_state['time']=0

if st.session_state['time']==0:
    st.toast("Successfully Launch To the Portal",icon='🙏')
    st.session_state['time']=1

if "login" not in st.session_state:
    st.session_state['login']=False

if "pass" not in st.session_state:
    st.session_state['pass']=''


sd=st.sidebar
if "name" not in st.session_state:
    st.session_state['name']=''
sd.markdown(f"***Welcome {st.session_state['name']}***")
  

if st.session_state['login']==False:
    with sd.form("Login_form"):
        st.session_state['pass']=st.text_input("Enter Your Password:",placeholder="enter password",type="password")
        st.session_state['name']=st.text_input("Enter Your Name:",placeholder="enter password",type="default")
        if st.form_submit_button('submit') :
                if st.session_state['pass']!='':
                    st.session_state['login']=True
                    st.toast("✅  Succesfully login")
                    st.success("✅  Succesfully login")

                    time.sleep(2)
                    st.rerun()
                else:
                    st.toast("⚠️  Please Enter correct password")
                    st.warning("⚠️ Please Enter correct password")

else:

    with sd.form("Logout_form"):
        pass1=st.text_input("Enter Your Password:",placeholder="enter password",type="password")
        if st.form_submit_button("Log out",use_container_width=True):
            if pass1==st.session_state['pass']:
                st.session_state['login']=False
                st.session_state['name']=''
                st.toast("✅  Succesfully logout")
                st.success("✅  Succesfully logout")
                time.sleep(2)
                st.rerun()
            else:
                st.toast("⚠️  Please Enter correct password")
                st.warning("⚠️ Please Enter correct password")

name=sd.text_input("Enter File Name",placeholder = "Enter File Name")
c1,c2=sd.columns(2)
if 'history' not in st.session_state:
    st.session_state['history']=[]

if c1.button("Clear History",use_container_width=True):
    st.session_state['history']=[]

if c2.button("Save History",use_container_width=True):
    if name!='':
        try:
            with open(f'{name}.json','r') as f:
                 file=json.load(f)
            for i in st.session_state['history']:
                file['History'].append(i)
            with open(f'{name}.json','w') as f:
                json.dump(file,f)
            st.toast("✅  Succesfully save")
        except Exception as e:
            sd.error(e)
if sd.button("Load History",use_container_width=True):
    if name!='':
        try:
            with open(f'{name}.json','r') as f:
                res=json.load(f)
                for i in res['History']:
                    st.session_state['history'].append(i)
                st.toast("✅  Succesfully save")
        except Exception as e:
            file = {"History": []}
            sd.error(e)
for i in st.session_state['history']:
    sd.subheader(i)
with st.form("api"):
    st.title("Play with API")
    st.selectbox("Select HTTP Methods:",['POST','GET','PUT','PATCH','DELETE'],key='method')
    try:
        a=st.text_input("Enter Your API")
        data=st.text_input("Enter in json",placeholder="json data")
        if st.form_submit_button("Submit",use_container_width=True):
            if(a!=''):
                
                match st.session_state['method']:
                    case 'GET':
                        response=rq.get(a,timeout=10,params={},headers={})
                    case 'POST':
                        response=rq.post(a,timeout=10,json=json.loads(data)if data else {})
                    case 'PUT':
                        response=rq.put(a,timeout=10,json=json.loads(data)if data else {})
                    case 'PATCH':
                        response=rq.patch(a,timeout=10,json=json.loads(data)if data else {})
                    case 'DELETE':
                        response=rq.delete(a,timeout=10)
                if response.status_code == 200:
                    st.success(f"✅ {response.status_code}")
                    st.session_state['history'].append({'Method':st.session_state['method'],"url":a,"status":response.status_code})
                    result=response.json()
                    st.code(json.dumps(result, indent=2))
                    df=py.DataFrame(result['data'])
                    st.dataframe(df)
                    time.sleep(5)
                    st.rerun()
                else:   
                    st.error(f"❌ {response.status_code}")
                    st.info("Try Other HTTP Method")
                    st.toast(f"❌{response.status_code} Error Pls Try In Diff Way")
                    time.sleep(2)
                    st.rerun()
                
            else:
                st.error("Enter Valid Data")
                st.toast("Enter Valid Data")
                time.sleep(2)
                st.rerun()
        
     
            
    except Exception as e:
        st.error(e)
        time.sleep(3)
        st.rerun()

if st.button("history"):
    st.write(st.session_state['history'])