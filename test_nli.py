from src.commonsense_retriever import retrieve_facts
from src.nli_checker import check_consistency

sentence = "The ice remained frozen in the hot sun."

facts = retrieve_facts(sentence)

prediction, best_fact, score = check_consistency(sentence, facts)

print("\nPrediction:", prediction)
print("Best Fact:", best_fact)
print("Confidence:", round(score * 100, 2), "%")