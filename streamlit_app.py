import streamlit as st
import pandas as pd
import numpy as np

st.title("Simple Streamlit Example")

data = np.random.randn(100)
bins = st.slider("Number of bins", 5, 30, 10)

st.write("Histogram would appear here")
if st.checkbox("Show raw data"):
    st.write(pd.DataFrame(data, columns=["value"]))
