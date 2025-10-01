## CV JOB MATCHER USING gemini-2.5-flash (personal project)
A simple web application based on **Streamlit** to analyze and provide a match score between Job Requirements and job seekers' CV/Resume files. The analysis is performed intelligently using Google's **Gemini 2.5 Flash API** model.

## Key Features

* **Multimodal Input:** Users can enter Job Requirements text and upload CVs in **PDF** format.
* **Intelligent Analysis:** Uses **Gemini 2.5 Flash** to compare qualifications in depth.
* **Structured Output:** Provides a **Match Score (percentage)**, analysis of **Strengths**, **Weaknesses**, and **CV Improvement Suggestions**.
* **Local Focus:** Relying on **Environment Variables** (`GEMINI_API_KEY`) for authentication.

## Requirements and Preparation

### 1. Library Installation

Ensure you have Python 3.8+ and install all the necessary libraries:

```bash
pip install streamlit google-genai pypdf
```

### 2. How To Run Application
#### 1. Create Enviroment Variables
    
Linux or macOS(Bash/Zsh)

```bash
export GEMINI_API_KEY='YOUR_API_KEY'
```

Windows (Command Prompt)

```bash
set GEMINI_API_KEY='YOUR_API_KEY'
```
#### 2. Streamlit Run
```bash
streamlit run cv_matcher.py
```
