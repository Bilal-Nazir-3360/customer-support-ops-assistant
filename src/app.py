import time

import streamlit as st

from policy_qa import answer_question

st.title("Customer Support Assistant")
st.caption("Prototype for support staff. Fictional data only. Do not enter real customer details.")

question = st.text_input("Ask a policy question")

if st.button("Ask"):
    if not question.strip():
        st.warning("Type a question first.")
    else:
        start = time.time()
        try:
            result = answer_question(question)
        except Exception as error:
            st.error(f"Could not get an answer: {error}")
        else:
            if result.answerable:
                st.success(result.answer)
                for source in result.sources:
                    st.caption(f"Source: {source}")
            else:
                st.warning(result.answer)
            st.caption(f"Response time: {time.time() - start:.1f} s")
