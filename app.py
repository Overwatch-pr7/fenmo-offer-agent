import streamlit as st
from agent.generate_offer import generate_offer_letter_for
from utilities.metadata_lookup import get_all_employee_names
import openai
from utilities.pdf_utilities import generate_pdf

st.set_page_config(page_title="Offer Letter Generator", layout="centered")

st.title("Offer Letter Generator")
st.caption("Built for Fenmo AI SWE Backend + AI Internship")

try:
    names = get_all_employee_names()
except Exception as e:
    st.error("Failed to load employee list.")
    st.exception(e)
    st.stop()

with st.form("offer_form"):
    employee_name = st.selectbox("Select Employee", options=names, index=0)
    submitted = st.form_submit_button("Generate Offer Letter")

if submitted:
    try:
        with st.spinner("Generating offer letter..."):
            letter = generate_offer_letter_for(employee_name.strip())
        st.success("Offer letter generated successfully!")
        st.code(letter, language="markdown")
                
        pdf_buffer = generate_pdf(letter)
        st.download_button(
        label="Download as PDF",
        data=pdf_buffer,
        file_name=f"{employee_name}_Offer_Letter.pdf",
        mime="application/pdf")

    except ValueError as e:
        st.error(f" {str(e)}")

    except openai.error.RateLimitError:
        st.error("OpenAI rate limit exceeded. Please check your API quota.")

    except openai.error.AuthenticationError:
        st.error("Invalid OpenAI API key. Set a valid key in your `.env` or environment.")

    except Exception as e:
        st.error("An unexpected error occurred.")
        with st.expander("Show detailed error traceback"):
            st.exception(e)
