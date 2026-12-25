import nltk
from nltk.corpus import wordnet as wn
from nltk.tokenize import word_tokenize
nltk.download('wordnet')
nltk.download('punkt')
nltk.download('omw-1.4')

def simple_lesk(word,sentence):
  context=set(w.lower() for w in word_tokenize(sentence))
  best_sense=None
  max_overlap=0
  for sesne in wn.synsets(word):
    signature=set(word_tokenize(sense.definition()))
    for ex in sense.examples():
      signature=set(word_tokenize(ex))
    overlap=len(context&set(w.lower() for w in signature))
    if overlap>max_overlap:
      max_overlap=overlap
      best_sense=sense
  return best_sense
sentence="He deposited the cash in the bank near the river after fishing."
result =simple_lesk("bank",senstence)
print("Sense: ",result.name())
print("Definition" ,result.definition())
