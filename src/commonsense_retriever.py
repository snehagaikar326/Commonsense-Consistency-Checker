import pandas as pd
import re

# Load dataset only once
knowledge_base = pd.read_csv("data/commonsense_data.csv")

# Common words to ignore
STOP_WORDS = {
    "the", "a", "an", "is", "are", "was", "were", "am",
    "in", "on", "at", "to", "of", "for", "and", "or",
    "with", "by", "from", "that", "this", "it", "be",
    "has", "have", "had", "can", "will", "would", "should"
}


def normalize_word(word):
    """
    Convert words to a simple base form.
    """

    word = word.lower()

    # Remove punctuation
    word = re.sub(r"[^a-z]", "", word)

    # Remove plural endings
    if word.endswith("ies") and len(word) > 4:
        word = word[:-3] + "y"

    elif word.endswith("es") and len(word) > 3:
        word = word[:-2]

    elif word.endswith("s") and len(word) > 3:
        word = word[:-1]

    return word


def retrieve_facts(sentence):

    words = sentence.split()

    # Normalize words
    words = [normalize_word(w) for w in words]

    # Remove stop words
    words = [w for w in words if w not in STOP_WORDS]

    fact_scores = {}

    for word in words:

        matches = knowledge_base[
            knowledge_base["keyword"].str.lower() == word
        ]

        for _, row in matches.iterrows():

            fact = row["fact"]

            if fact not in fact_scores:
                fact_scores[fact] = 0

            fact_scores[fact] += 1

    # Sort by relevance
    sorted_facts = sorted(
        fact_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return [fact for fact, score in sorted_facts]