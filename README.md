# Smartpath: AI Career & Resume Recommender

**Smartpath** is an AI-powered Applicant Tracking System (ATS) resume evaluator and career assistant built with **Streamlit** and **Google Gemini (`gemini-1.5-flash`)**. It analyzes uploaded PDF resumes against target job descriptions to provide match percentages, missing keywords, skill-gap recommendations, project ideas, and an automated `.docx` resume generator.

## 🚀 Features

* **Resume vs. Job Description Evaluation:** Simulates a Technical HR Manager review to highlight candidate strengths, weaknesses, and overall role alignment.
* **ATS Match Score & Keyword Gap Analysis:** Calculates an estimated percentage match and extracts missing hard skills, technical terms, and industry keywords to improve ATS ranking.
* **Skill Improvement & Learning Roadmap:** Recommends actionable technical improvements along with targeted YouTube, Udemy, and Coursera courses tailored to the job description.
* **AI-Driven Project Ideation:** Suggests relevant resume-worthy project ideas aligned with the target role.
* **Automated `.docx` Resume Generator:** Generates a formatted, downloadable Word document (`.docx`) directly from a user's self-description, skills, and achievements using `python-docx`.

## 🛠️ Tech Stack

* **Frontend / UI:** Streamlit (with custom CSS styling)
* **AI / LLM:** Google Generative AI (`gemini-1.5-flash`)
* **Document & Image Processing:** `pdf2image`, `Pillow (PIL)`, `python-docx`
* **Environment Management:** `python-dotenv`

## ⚙️ Local Setup & Installation

### 1. Prerequisites
* Python 3.9 or higher
* **Poppler** installed on your system (required by `pdf2image` to convert PDF pages to images)
* A valid **Google Gemini API Key**

### 2. Clone the Repository
```bash
git clone https://github.com/rajayush2/spambit.git
