# AI PDF Q&A Bot - Ask questions from any PDF using LLM
# Uses Google Gemini API + PyMuPDF

import os
import fitz  # PyMuPDF
import google.generativeai as genai

# Put your Gemini API key here - get free key from aistudio.google.com
GEMINI_API_KEY = "PASTE_YOUR_KEY_HERE"
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

def read_pdf(pdf_path):
    """Read text from PDF"""
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def ask_question(pdf_text, question):
    """Ask LLM a question from PDF"""
    prompt = f"""
    You are a helpful AI assistant.
    Answer the question ONLY from the PDF text given below.

    PDF Text:
    {pdf_text[:8000]}

    Question: {question}
    Answer in simple points:
    """
    response = model.generate_content(prompt)
    return response.text

if __name__ == "__main__":
    pdf_path = input("Enter PDF path: ")
    pdf_text = read_pdf(pdf_path)
    print("PDF loaded! Ask questions, type 'exit' to stop.")
    while True:
        q = input("\nYour Question: ")
        if q.lower() == "exit":
            break
        answer = ask_question(pdf_text, q)
        print("\nAI Answer:", answer)
