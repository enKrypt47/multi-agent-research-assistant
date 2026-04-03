import streamlit as st
from graph import graph

st.title("Multi-Agent Research Assistant")

query = st.text_input("Ask question")

if st.button("Run"):
    result = graph.invoke({
        "query": query
    })

    st.write(result["final"])