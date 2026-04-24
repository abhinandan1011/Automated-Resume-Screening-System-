import string
import pdfplumber
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Extract text from PDF
def extract_text_from_pdf(pdf_file):
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    return text

# Clean text
def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    stopwords = set([
        "and", "or", "the", "a", "an", "in", "on", "with", "for", "to", "of",
        "at", "by", "is", "are", "was", "were", "this", "that", "it", "as"
    ])
    words = text.split()
    words = [word for word in words if word not in stopwords]
    return " ".join(words)

# Calculate similarity
def calculate_similarity(job_description, resume_text):
    documents = [job_description, resume_text]
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    return similarity[0][0]
