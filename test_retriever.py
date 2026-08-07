from src.commonsense_retriever import retrieve_facts

sentence = "The ice remained frozen in the hot sun."

facts = retrieve_facts(sentence)

print("Retrieved Facts:\n")

for fact in facts:
    print("-", fact)