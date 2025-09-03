import pdfplumber
import docx

# A list of common tech skills to look for. You can expand this!
KEYWORD_LIST = ['python', 'django', 'javascript', 'sql', 'rest api', 'cloud', 'aws', 'azure', 'ibm cloud', 'data science', 'machine learning', 'devops']

def extract_text_from_file(file):
    """
    Extracts text from a PDF or DOCX file object.
    """
    full_text = ""
    # Check if the file is a PDF
    if file.name.endswith('.pdf'):
        try:
            with pdfplumber.open(file) as pdf:
                for page in pdf.pages:
                    full_text += page.extract_text() or ""
        except Exception as e:
            # You can add better error handling here later
            print(f"Error extracting text from PDF: {e}")
            return ""

    # Check if the file is a DOCX
    elif file.name.endswith('.docx'):
        try:
            doc = docx.Document(file)
            full_text = " ".join([paragraph.text for paragraph in doc.paragraphs])
        except Exception as e:
            print(f"Error extracting text from DOCX: {e}")
            return ""
    
    return full_text

def analyze_documents(resume_file, job_description_text):
    """
    Performs a simple keyword analysis to find matches.
    """
    resume_text = extract_text_from_file(resume_file)
    job_desc_lower = job_description_text.lower()
    resume_lower = resume_text.lower()

    # Find which keywords are in the job description and the resume
    matched_skills = [skill for skill in KEYWORD_LIST if skill in resume_lower and skill in job_desc_lower]
    
    # Find keywords that are in the job description but not the resume
    missing_skills = [skill for skill in KEYWORD_LIST if skill not in resume_lower and skill in job_desc_lower]

    # Calculate a simple match score
    job_desc_keywords_count = len([skill for skill in KEYWORD_LIST if skill in job_desc_lower])
    if job_desc_keywords_count > 0:
        match_score = len(matched_skills) / job_desc_keywords_count * 100
    else:
        match_score = 0

    return {
        'match_score': match_score,
        'matched_skills': matched_skills,
        'missing_skills': missing_skills,
        'extracted_resume_text': resume_text
    }
