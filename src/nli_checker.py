from transformers import pipeline

# Load the pretrained Natural Language Inference model
classifier = pipeline(
    "text-classification",
    model="cross-encoder/nli-distilroberta-base"
)


def check_consistency(user_sentence, facts):
    """
    Compare the user's sentence with the retrieved commonsense facts
    using a pretrained Natural Language Inference (NLI) model.
    """

    # No facts found
    if not facts:
        return (
            "⚠ Unknown",
            "No relevant commonsense facts found.",
            0.0
        )

    best_fact = ""
    best_score = 0.0
    prediction = "⚠ Unknown"

    # Check every retrieved fact
    for fact in facts:

        # Combine sentence and fact
        combined_text = user_sentence + " [SEP] " + fact

        # Get prediction from the model
        result = classifier(combined_text)

        output = result[0]

        label = output["label"]
        score = output["score"]

        # Keep the highest-confidence result
        if score > best_score:

            best_score = score
            best_fact = fact

            if "contradiction" in label.lower():
                prediction = "❌ Inconsistent"

            elif "entailment" in label.lower():
                prediction = "✅ Consistent"

            else:
                prediction = "⚠ Uncertain"

    return prediction, best_fact, best_score