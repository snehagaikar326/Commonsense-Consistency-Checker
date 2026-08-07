import streamlit as st

from src.preprocessing import clean_text
from src.commonsense_retriever import retrieve_facts
from src.nli_checker import check_consistency


# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Commonsense Logical Consistency Checker",
    page_icon="🧠",
    layout="wide"
)

# -------------------------------
# Title
# -------------------------------
st.title("🧠 Commonsense-Based Logical Consistency Checker")

st.write("""
This application checks whether a sentence is logically consistent
using a local commonsense knowledge base and a pretrained AI model.
""")

# -------------------------------
# User Input
# -------------------------------
user_text = st.text_area(
    "Enter a sentence:",
    height=180
)

# -------------------------------
# Button
# -------------------------------
if st.button("Check Consistency"):

    if user_text.strip() == "":
        st.warning("Please enter a sentence.")

    else:

        cleaned_text = clean_text(user_text)

        facts = retrieve_facts(cleaned_text)

        prediction, best_fact, confidence = check_consistency(
            cleaned_text,
            facts
        )

        st.success("Sentence processed successfully!")

        st.write("## Original Text")
        st.write(user_text)

        st.write("## Cleaned Text")
        st.write(cleaned_text)

        st.write("## Retrieved Commonsense Facts")

        if facts:

            for fact in facts:
                st.write("•", fact)

        else:

            st.warning("No relevant commonsense facts found.")

        st.write("## AI Prediction")

        if prediction == "✅ Consistent":
            st.success(prediction)

        elif prediction == "❌ Inconsistent":
            st.error(prediction)

        else:
            st.warning(prediction)

        st.write("## Most Relevant Fact")
        st.info(best_fact)

        st.write("## Confidence Score")
        st.progress(min(confidence, 1.0))
        st.write(f"{confidence*100:.2f}%")