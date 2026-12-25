qa = {
    "what is nlp": "NLP stands for Natural Language Processing.",
    "what is python": "Python is a high-level programming language.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is ml": "ML stands for Machine Learning."
}

q = input("Enter your question: ").lower().strip(" ?")
print("Answer:", qa[q]) if q in qa else print("Sorry, answer not found.")



from transformers import pipeline  # Import high-level pipeline utility from Hugging Face transformers

# Load a question-answering pipeline using DistilBERT (cased, SQuAD-tuned) on PyTorch ("pt")
qa = pipeline(
    "question-answering",
    model="distilbert-base-cased-distilled-squad",
    framework="pt",
)

# Context passage from which answers will be extracted
data = """ Python is a high level programming language created by Guido van Rossum and first released in 1991.
It is designed to be easy to read and write, making it accessible for beginners while also powerful enough for experts."""

print("Hi")  # Print greeting before running queries

# Iterate over each question in the list
for q in ["who created python?", "What for python is designed?"]:
    # Run QA model on `q` using `data` as context, extract the `'answer'` text, and print formatted output
    print(f"Questions : {q}\nAnswer {qa(question=q, context=data)['answer']}\n")

