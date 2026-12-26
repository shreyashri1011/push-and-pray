import spacy
nlp=spacy.load("en_core_web_sm")
text="The running dogs were barking loudly at the cats."
doc=nlp(text)
print(f"{'Token' :<12} {'Lemma':<12}")
print("-" *24)
for token in doc:
  print(f"{token.text:<12} {token.lemma_:<12}")


----------------------------------------------------------

import nltk
from nltk.stem import PortStemmer,WordNetLemmatizer
from nltk.tokenize import word_tokenize
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')
nltk.download('omw-1.4')

text="The striped bats are handing one their feet for best score geese computerised flying walking"
tokens=word_tokenize(text)
stemmer=PortStemmer()
lemmatizer=WordNetLemmatizer()
print(f"{'Original Word':<15} {'Stemmed':<15}{'Lemmatized'}")
print("-" * 45)
for word in tokens:
  stemmed=stemmer.stem(word)
  lemmatized=lemmatizer.lemmatize(word)
  print(f"{word:<15}{lemmatized}")
  

