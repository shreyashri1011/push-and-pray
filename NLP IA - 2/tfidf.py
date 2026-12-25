import math
docs=[
  "the cat sat on the mat .",
  "the dog played in the park. ",
  "cat and dog are great pets . "
]
def preprocess(doc):
  return [word.lower().strip(".,") for word in doc.split() if word.lower().strip(".,")]

preprocessed_docs=[preprocess(doc) for doc in docs]

def compute_tf(term,doc_words):
  term_count=doc_words.count(term)
  return term_count/len(doc_words)

def compute_idf(term,all_docs):
  N=len(all_docs)
  docs_with_terms=sum(1 for doc in all_docs if term in doc)
  return math.log(N/docs_with_terms , 10) if docs_with_terms>0 else 0.0

term="cat"
tf_score=[compute_tf(term,doc) for doc in processed_docs]
idf_score=compute_idf(term,processed_docs)
tfidf_scores=[tf * idf_score for tf in tf_score]
print(f"term : '{term}'")
for i,tf in enumerate(tf_scores,1):
  print(f"Doc {i} : {tf:.3f}")
print(f"\n IDF scores for '{term}' : {idf_score:.3f}")
print("\n TF - IDF scores ")
for i , score in enumerate (tfidf_scores,1):
  print(f"Doc {i} : {score:.3f}")
