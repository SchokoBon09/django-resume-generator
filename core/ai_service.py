import os
import google.generativeai as genai

genai.configure(api_key=os.getenv('GEMINI_API_KEY'))


def generate_summary(prompt_text):

    model = genai.GenerativeModel('gemini-2.5-flash')


    clean_prompt = f"{prompt_text}. IMPORTANT: Provide ONLY plain text. Do NOT use any markdown formatting, asterisks (**), or bold text."

    response = model.generate_content(clean_prompt)

    final_text = response.text.replace('**', '')

    return final_text.strip()