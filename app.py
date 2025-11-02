# -----------------------------------------------------
# FINAL HACKATHON CODE: AI CLAIMS ASSISTANT
# -----------------------------------------------------

import streamlit as st
from PIL import Image
import pytesseract
import re
import io

# -----------------------------------------------------------------
# 1. --- THE AI "BRAIN" ---
# This is the function that does all the work.
# -----------------------------------------------------------------
def extract_claim_data(image_file):
    """
    Takes an uploaded bill, runs OCR, and extracts claim data.
    """
    img = Image.open(image_file)
    raw_text = pytesseract.image_to_string(img)
    
    extracted_data = {}
    
    # -----------------------------------------------------
    # TODO: THIS IS YOUR MAIN TASK FOR THE NEXT 3 HOURS
    # -----------------------------------------------------
    # You MUST edit these regex patterns to match your sample images.
    # Look at the raw_text (which we'll print) and fix these.
    
    regex_patterns = {
        # Tries to find "Patient Name" and captures letters/spaces/dots after it
        "Patient Name": r"Patient Name[:\s]+([A-Za-z\s\.]+?)(?=\s*\d|\n)",
        
        # Tries to find "Hospital Name" and captures the line
        "Hospital Name": r"Hospital Name[:\s]+(.*?)\n",
        
        # Tries to find a 10-digit invoice number
        "Invoice No": r"Invoice No[:\s]+(\d{10})",
        
        # Tries to find a number like 50,000.00 or 50000.00
        "Total Amount": r"(Total Amount|Grand Total|Total Due)[\s:Rs.]*([\d,]+\.\d{2})"
    }
    
    # We will also print the raw text to help you debug!
    extracted_data["DEBUG_OCR_OUTPUT"] = raw_text
    
    # Loop through all your patterns
    for key, pattern in regex_patterns.items():
        match = re.search(pattern, raw_text, re.IGNORECASE | re.DOTALL)
        if match:
            # Get the *last* captured group (the data we want)
            value = match.groups()[-1].strip()
            extracted_data[key] = value
            
    return extracted_data

# -----------------------------------------------------------------
# 2. --- THE WEB APP UI (Streamlit) ---
# This is your final demo interface.
# -----------------------------------------------------------------

st.set_page_config(page_title="AI Claims Assistant", page_icon="🤖")
st.title("🤖 AI Insurance Claims Assistant")
st.subheader("We read your bills so you don't have to.")

# --- LEVEL 1: FAQ / "Chatbot" Demo ---
st.header("Frequently Asked Questions")
with st.expander("How do I file a claim?"):
    st.write("To file a claim, please upload your hospital bill or discharge summary below. Our AI will pre-fill the information for you.")
with st.expander("My document scan failed, what do I do?"):
    st.write("If the AI cannot read your document, it may be too blurry. Please try again with a clearer photo. If it still fails, your case will be automatically sent to a human agent for review.")

# --- LEVEL 1: Document Upload ---
st.header("Upload Your Document")
uploaded_file = st.file_uploader("Upload your Hospital Bill or Claim Form (JPG, PNG)", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    
    st.image(uploaded_file, caption="Your Uploaded Document", width=400)
    
    if st.button("Analyze Document"):
        
        # --- Run the "Brain" ---
        with st.spinner("AI is reading your document... This may take a moment."):
            data = extract_claim_data(uploaded_file)
        
        # Get the debug text
        debug_text = data.pop("DEBUG_OCR_OUTPUT", "OCR failed.")
        
        # --- LEVEL 2: HUMAN HANDOFF (DEMO) ---
        if not data:
            st.error("AI analysis failed. This document is unclear.")
            st.warning("🤖 **Action:** Your case is being sent to a human agent for manual review.")
            
            st.subheader("Debug: Raw OCR Text")
            st.text_area("OCR Output", debug_text, height=300)
        
        # --- SUCCESS & FRAUD CHECK (DEMO) ---
        else:
            st.success("AI extraction complete!")
            st.subheader("Extracted Claim Data:")
            st.json(data)
            
            # --- "FRAUD DETECTION" DEMO ---
            st.subheader("Automated Checks:")
            try:
                # A simple rule-based fraud check
                amount_str = data.get("Total Amount", "0").replace(",", "")
                amount = float(amount_str)
                
                if amount > 50000.00:
                    st.warning(f"⚠️ **Flagged (High-Value):** Claim of {amount_str} exceeds Rs. 50,000 and requires manual verification.")
                else:
                    st.success(f"✅ **Approved (Auto):** Claim of {amount_str} is within auto-approval limits.")
                    
            except Exception as e:
                st.info("Could not run automated amount check.")
            
            # Show the debug text in an expander
            with st.expander("See Raw OCR Text (for Debugging)"):
                st.text_area("OCR Output", debug_text, height=300)