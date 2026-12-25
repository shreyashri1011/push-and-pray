import nltk
from nltk.tokenize import word_tokenize,sent_tokenize
from nltk.corpus import stopwords
nltk.download('punkt')
nltk.download('stopwords')

text="Natural Language processing is amazing. It helps machines understand human test efficiently."
sentences=sent_tokenize(text)
print("Sentences:",sentences)

words=word_tokenize(text)
print("words: ",words)

stop_words=set(stopwords.words('english'))
filtered_words=[w for w in words if w.lower() not in stop_words]
print("Filtered Words ( without stopwords): ",filtered_words)

---------------------------------------------------------------------------

import spacy
nlp=spacy.load("en_core_web_sm")
text="Natural Language Processing is amazing. It helps machines understand human text efficiently."
doc=nlp(text)

sentences=[sent.text for sent in doc.sents]
print("Sentences: ",sentences)
filtered_token=[token.text for token in doc if not token.is_stop and not token.is_punct]
print("Filtered tokens:", filtered_tokens)

----------------------------------------------------------------------------
      
