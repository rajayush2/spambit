from dotenv import load_dotenv

load_dotenv()
import base64
import streamlit as st
import os
import io
from PIL import Image 
import pdf2image
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
 
 
import streamlit as st
import base64
from docx import Document
import io

import re
from docx import Document
import io

def generate_docx_from_text(text):
    buffer = io.BytesIO()
    doc = Document()

    for line in text.split("\n"):
        if line.strip() != "":
            if line.strip().endswith(":"):  # Treat as section header
                doc.add_heading(line.strip(), level=1)
            else:
                para = doc.add_paragraph()

                # Regex: match *word* or **word**
                parts = re.split(r'(\*{1,2}[^*]+\*{1,2})', line)

                for part in parts:
                    if re.fullmatch(r'\*{1,2}[^*]+\*{1,2}', part):
                        clean_text = part.strip("*")  # remove * or **
                        para.add_run(clean_text).bold = True
                    else:
                        para.add_run(part)

    # Save to buffer
    doc.save(buffer)
    buffer.seek(0)
    return buffer




st.set_page_config(page_title="Full Local Image Background", layout="wide")

# Function to encode local image file to base64
def get_base64_of_image(image_file):
    with open(image_file, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

# Path to your local image
image_path = "ai4.jpg"  # Change this to your image file name
img_base64 = get_base64_of_image(image_path)

# CSS for full background image
page_bg_img = f"""
<style>
[data-testid="stAppViewContainer"] {{
    background-image: url("data:image/jpg;base64,{img_base64}");
    background-size: 100% 100%; /* Shows full image */
    background-position: cover;
    background-repeat: no-repeat;
    background-attachment: fixed;
    background-color: black; /* Fills gaps if image doesn't cover */
}}
[data-testid="stHeader"] {{
    background: rgba(0,0,0,0);
}}
</style>
"""

# Inject CSS
st.markdown(page_bg_img, unsafe_allow_html=True)

# Content
#st.title("Local Full Image Background")
#st.write("This background is loaded from a local image file.")

# Create a persistent chat session
model = genai.GenerativeModel("gemini-1.5-flash")
chat = model.start_chat(history=[])

def get_gemini_response(input_text, pdf_content=None, prompt=""):
    # Build the message
    parts = [input_text]
    if pdf_content is not None:
        parts.append(pdf_content[0])
    if prompt:
        parts.append(prompt)

    # Send to chat
    response = chat.send_message(input_text + "\n" + prompt)

    

    return response.text

print(chat.history)

 

def input_pdf_setup(uploaded_file):
    if uploaded_file is not None:
        ## Convert the PDF to image
        images=pdf2image.convert_from_bytes(uploaded_file.read())

        first_page=images[0]

        # Convert to bytes
        img_byte_arr = io.BytesIO()
        first_page.save(img_byte_arr, format='JPEG')
        img_byte_arr = img_byte_arr.getvalue()

        pdf_parts = [
            {
                "mime_type": "image/jpeg",
                "data": base64.b64encode(img_byte_arr).decode()  # encode to base64
            }
        ]
        return pdf_parts
    else:
        raise FileNotFoundError("No file uploaded")

## Streamlit App
import streamlit as st

 
# Set page config 

 

st.set_page_config(page_title="ATS Resume EXpert")
st.markdown(
    """
    <style>
    h1 {
        color: black !important;
        font-size: 100px;
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.header("Smartpath: AI Career and Project Recommender")
st.markdown(
    """
    <style>
    p {
        color: black !important;
        font-size: 70px; /* Increased font size */
    }
    </style>
    """,
    unsafe_allow_html=True
)

input_text=st.text_area("Job Description: ",key="input")
uploaded_file=st.file_uploader("Upload your resume(PDF)...",type=["pdf"])
st.markdown("""
    <style>
    div.stButton > button:first-child {
        color: black;
        background-color: #BEBEBE;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 18px;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)



if uploaded_file is not None:
    st.write("PDF Uploaded Successfully")

st.markdown("""
    <style>
    div.stButton > button:first-child {
        background-color: #D7E5F0;
        color: white;
        padding: 12px 24px;
        border: none;
        border-radius: 8px;
        font-size: 16px;
        transition: 0.3s;
    }

    div.stButton > button:first-child:hover {
        background-color: #808080; /* hover color */
        transform: scale(1.05);
    }
    </style>
""", unsafe_allow_html=True)

submit1 = st.button("Tell Me About the Resume")

submit2 = st.button("How Can I Improvise my Skills")

submit3 = st.button("What are the keywords that are missing")

submit4 = st.button("Percentage match")

submit6 = st.button("Generate AI driven Project ideas")

submit7 = st.button("Resources to boost/enhance your skill and resume ")

input_prompt1 = """
 You are an experienced Technical Human Resource Manager,your task is to review the provided resume against the job description. 
  Please share your professional evaluation on whether the candidate's profile aligns with the role. 
 Highlight the strengths and weaknesses of the applicant in relation to the specified job requirements.
"""

input_prompt2 = """You are a skilled ATS (Applicant Tracking System) scanner with expertise in data science, machine learning, artificial intelligence, web development, and ATS functionality. Your task is to evaluate a resume against a provided job description. Provide a detailed score, highlight strengths and weaknesses, and give actionable recommendations for improvement. Also, suggest technical and non-technical ways I can improve my skills in ATS app development, including backend logic, parsing accuracy, ranking algorithms, compliance, and user experience. Offer tips for staying up-to-date with ATS trends and for making resumes more ATS-friendly."""

input_prompt3 = """You are an expert ATS (Applicant Tracking System) and resume optimization specialist. Compare the following job description with the provided resume. Identify the exact keywords, skills, and phrases from the job description that are missing or insufficiently represented in the resume. Focus on hard skills, technical terms, certifications, and relevant industry jargon that would improve ATS ranking. Return the missing keywords in a clear, comma-separated list, without adding unrelated terms."""

input_prompt4 = """
You are an skilled ATS (Applicant Tracking System) scanner with a deep understanding of data science and ATS functionality, 
your task is to evaluate the resume against the provided job description. give me the percentage of match if the resume matches
the job description. First the output should come as percentage and then keywords missing and last final thoughts.
"""
input_prompt6 = """You are a skilled ATS (Applicant Tracking System) scanner with expertise in data science, machine learning, artificial intelligence, web development, and ATS functionality. Your task is to evaluate a resume against a provided job description. Provide  some project ideas which will be helpful for the job/internship and can be displayed in resume """

input_prompt7 = """
 You are a skilled ATS (Applicant Tracking System) scanner with expertise in data science, machine learning, artificial intelligence, web development, and ATS functionality. Your task is to evaluate a resume against a provided job description. Provide  some  course from youtube ,udemy, coursera   by studying this we will get the specific skill and knowledge of skills which is required for the provided jo description and put the sentence which is in between ** ** , *** *** 
"""

if submit1:
    if uploaded_file is not None:
        pdf_content=input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt1,pdf_content,input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please uplaod the resume")

elif submit2: 
    if uploaded_file is not None:
        pdf_content=input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt2,pdf_content,input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please upload the resume")

elif submit3:
    if uploaded_file is not None:
        pdf_content=input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt3,pdf_content,input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please upload the resume")

elif submit4:
    if uploaded_file is not None:
        pdf_content=input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt4,pdf_content,input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please upload the resume")

if submit6:
    if uploaded_file is not None:
        pdf_content=input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt6,pdf_content,input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please uplaod the resume")

if submit7:
    if uploaded_file is not None:
        pdf_content=input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt7,pdf_content,input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please uplaod the resume")


input_text1=st.text_area("Self Description (provide some basic details,skills,achievments): ",key="self_desc_input")
submit5 = st.button("Generate your own resume")

input_prompt5 = """
You are an skilled ATS (Applicant Tracking System) scanner with a deep understanding of data science and ATS functionality, 
your task is to generate the resume against the provided self description. give me the .docx format so that i can edit with the proper format for the resume and dont write this : I can't create a .docx file directly as I am a text-based AI. However, I can provide you with the resume content formatted in a way that is easily copy-and-pasteable into a word processor like Microsoft Word or Google Docs, where you can then save it as a .docx file and customize the formatting to your liking.
"""

if submit5:
    response = get_gemini_response(input_prompt5, pdf_content=None, prompt=input_text1)
    st.subheader("Generated Resume")
    st.write(response)

    # Convert AI response to DOCX
    docx_buffer = generate_docx_from_text(response)

    # Provide download button
    st.download_button(
        label="📄 Download Resume as Word (.docx)",
        data=docx_buffer,
        file_name="Generated_Resume.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )

 