import PyPDF2
import docx
import os


def clean_text(text):
    """
    Basic cleaning for extracted resume text.
    Removes extra spaces and unwanted characters.
    """
    if not text:
        return ""

    # Normalize whitespace
    text = text.replace("\n", " ")
    text = " ".join(text.split())

    return text.strip()


def extract_text_from_pdf(file_path):
    """
    Extract text from PDF file.
    """
    text = ""

    try:
        with open(file_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)

            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + " "

    except Exception as e:
        print(f"PDF extraction error: {e}")
        return ""

    return clean_text(text)


def extract_text_from_docx(file_path):
    """
    Extract text from DOCX file.
    """
    text = ""

    try:
        doc = docx.Document(file_path)

        for paragraph in doc.paragraphs:
            if paragraph.text:
                text += paragraph.text + " "

    except Exception as e:
        print(f"DOCX extraction error: {e}")
        return ""

    return clean_text(text)


def extract_text(file_path):
    """
    Auto-detect file type and extract text.
    Supports PDF and DOCX.
    """

    if not os.path.exists(file_path):
        return ""

    if file_path.lower().endswith(".pdf"):
        return extract_text_from_pdf(file_path)

    elif file_path.lower().endswith(".docx"):
        return extract_text_from_docx(file_path)

    else:
        return ""
