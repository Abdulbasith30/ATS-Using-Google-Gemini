import os
from dotenv import load_dotenv
load_dotenv()
print("DEBUG KEY:", os.getenv("GOOGLE_API_KEY"))
import streamlit as st
import PIL as image 
import pdf2image
import google.generativeai as genai
import io
import base64


genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(prompt, pdf_content, user_input):
    model=genai.GenerativeModel('gemini-1.5-flash-latest')
    response=model.generate_content([prompt, pdf_content[0], user_input])
    return response.text

def input_pdf_setup(uploaded_file):
        if uploaded_file is not None:
            images=pdf2image.convert_from_bytes(uploaded_file.read())
            first_page=images[0]

            img_byte_arr= io.BytesIO()
            first_page.save(img_byte_arr, format='JPEG')
            img_byte_arr=img_byte_arr.getvalue()

            Pdf_parts = [
                {
                    "mime_type":"image/jpeg",
                    "data":base64.b64encode(img_byte_arr).decode()
                }
            ]
            return Pdf_parts
        else:
             raise FileNotFoundError("No file uploaded")
        

st.set_page_config(page_title="ATS Resume Expert")
st.header("ATS Tracking System")
input_text=st.text_area("JOb Descryption",key="input_text")
uploaded_file=st.file_uploader("Upload Your resume(PDF)...",type=["pdf"])

if uploaded_file is not None:
     st.write("PDF uploaded successfully")

submit1=st.button("Tell me about the resume")
#submit2=st.button("How can I improve my skills")
submit3=st.button("Percentage Match")

input_prompt1="""
 You are am experienced HR with tech experience in the field of Data Science,Full Stack,Web development,Bigdata Engineering,
Devops,Data Analyst,your task is to review the provided resume against the job descryption for these profiles.Please share your professional 
evaluation on whether the candidate's profile aligns with the job descryption. Highlight the strength and weaknesses of the applicant in 
relation to the specified job role."""
     
input_prompt3="""
You are a skilled ATS(Application TRacking System Scanner) with a deep understanding of data science,Full Stack,Web development,Bigdata Engineering,
Devops,Data Analyst and deep ATS functionality. Your task is to evaluate the resume against the provided job descryption. Give me the percentage 
match if the resume matches the job descryption. First the output should come as percentage and the key words missing and final thoughts  """

if submit1:
    if uploaded_file is not None:
        pdf_content=input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt1,pdf_content,input_text)
        st.subheader("The REsponse is")
        st.write(response)
    else:
        st.write("Please upload the resume")

elif submit3:
    if uploaded_file is not None:
        pdf_content=input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt3,pdf_content,input_text)
        st.subheader("The respomse is")
        st.write(response)
    else:
        st.write("Please Upload the resume")








