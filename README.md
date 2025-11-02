# 🤖 AI Insurance Claims Assistant
Submission for the WnCC x Loop AI/ML Hackathon 2025.

**Team Name:** Syscon
**Team Leader:** Pamanji Nagaraju

---

## 1. The Problem (Theme 4)
The insurance claim process is slow, manual, and full of paperwork. Patients (employees) get confusing bills, and HR/insurance teams have to manually enter data, which leads to delays, errors, and frustration.

## 2. Our Solution
An AI-powered assistant that automates the first 90% of a claim.

* **Level 1 (AI Extraction):** A user uploads a photo of their hospital bill. Our app uses **Tesseract (OCR)** and a **custom regex engine** to instantly read the document and extract key data like `Patient Name` and `Total Amount`.
* **Level 1 (AI Checks):** The app automatically runs a high-value check (e.g., `if amount > 50,000`).
* **Level 2 (Human Handoff):** If the AI fails to read the document (e.g., it's too blurry), it is **automatically flagged for a human agent**.

This one app saves time, reduces errors, and makes the claim process faster for everyone.

## 3. Tech Stack
* **Python**
* **Streamlit** (for the web app)
* **Pytesseract (OCR)** (for reading images)
* **Regex** (for data extraction)

## 4. How to Run
1. Clone this repo.
2. Install dependencies:
   `pip install streamlit pytesseract opencv-python-headless`
3. (Windows only) Install the Tesseract engine: [Tesseract Installer](https://github.com/UB-Mannheim/tesseract/wiki)
4. Run the app:
   `python -m streamlit run app.py`
