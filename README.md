# 🧠 Commonsense-Based Logical Consistency Checker for AI-Generated Text

## 📌 Overview

This project is a Streamlit-based web application that evaluates whether a sentence is logically consistent using a combination of:

- Text preprocessing
- Commonsense knowledge retrieval
- A local commonsense knowledge base
- A pretrained Hugging Face Natural Language Inference (NLI) model

The application retrieves relevant commonsense facts from a local dataset and compares them with the user's input to estimate logical consistency.

---

## Features

- Text preprocessing
- Local commonsense knowledge retrieval
- Pretrained transformer model
- Logical consistency prediction
- Confidence score
- Interactive Streamlit interface

---

## Technologies Used

- Python
- Streamlit
- Transformers (Hugging Face)
- Pandas
- PyTorch

---

## Project Structure

```
Commonsense-Consistency-Checker
│
├── assets/
├── data/
│   └── commonsense_data.csv
│
├── src/
│   ├── preprocessing.py
│   ├── commonsense_retriever.py
│   └── nli_checker.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Commonsense-Consistency-Checker.git
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## Example

Input

```
The ice remained frozen in the hot sun.
```

Output

```
Prediction:
Inconsistent
```

---

## Future Improvements

- Larger commonsense knowledge base
- Improved semantic retrieval
- Better contradiction detection
- Support for multiple languages

---

## Author

Sneha
Master's Project