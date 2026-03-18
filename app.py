import streamlit as st
from agent import agent

st.title("AI Coding Agent")

st.write("Ask anything related to programming.")

user_prompt = st.text_area("Enter your coding request")

if st.button("Run Agent"):

    if user_prompt:

        with st.spinner("Agent thinking..."):

            response = agent.run(user_prompt)

        st.subheader("Output")

        # detect if response is code
        if "def " in response or "class " in response:
            st.code(response, language="python")
        else:
            st.write(response)