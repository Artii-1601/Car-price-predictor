import streamlit as st
import pandas as pd
import pickle

st.set_page_config(page_title='Car Price Predictor',page_icon='price.png')
st.title('Welcome to Car Price Predictor')
st.subheader('Know your car value instantly')
df=pd.read_csv('Newcopy_df.csv')
objects={}
for i in df.columns:
    if df[i].dtype==object:
        objects[i]=list(df[i].unique())
        objects[i].sort()

with open('RFmodel.pkl','rb') as file:
    model=pickle.load(file)

with st.container(border=True):
    col1,col2=st.columns(2)
    brand=col1.selectbox('Car Brand',options=objects['Brand'])
    carmodel=col2.selectbox('Car Model',options=objects['Model'])
    year=st.number_input('Year of Manufacture',min_value=2000,step=0)
    c1,c2=st.columns(2)
    engine=c1.number_input('Engine size(liters)')
    mileage=c2.number_input('Mileage (Total Kilometers Driven)')
    fueltype=c1.selectbox('Fuel Type',options=objects['Fuel Type'])
    trans=c2.selectbox('Transmission Type',options=objects['Transmission'])
    in_vals=[[objects['Brand'].index(brand),objects['Model'].index(carmodel),year,engine,mileage,
              objects['Fuel Type'].index(fueltype),objects['Transmission'].index(trans)]]
    c1,c2,c3=st.columns([1.5,1.6,1])
    if c2.button('Predict price'):
        out=model.predict(in_vals)
        price = round(out[0], 2)
        st.subheader(f"Price 💰: ₹{price:,.2f}")
