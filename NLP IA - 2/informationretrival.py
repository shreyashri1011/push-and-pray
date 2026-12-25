import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
nltk.download("stopwords",quiet=True)

stop=set(stopwords.words("english"))
ps=PorterStemmer()
def preprocess(text):
  return [ps.stem(w) for w in re.findall(r"\w+",text.lower()) if w not in stop]

docs = [
    "Python is programming language, Python is popular for data science",
    "Information retrieval is a field of cs",
    "stemming helps in information retrieval",
    "information retrieval stop word removal improves the efficiency",
]

index={}
for i,d in enumerate(docs):
  for t in set(preprocess(d)):
    index.setdefault(t,set()).add(i)

def search(query):
  sets=[index.get(t,set()) for t in preprocess(query)]
  return sorted(set.intersection(*sets)) if sets else []
print("Query : ", search("Information Retrieval"))
