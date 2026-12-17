from collections import defaultdict  # Provides a dict that auto-creates a default value for new keys
import re  # Provides regular expressions for extracting words
import nltk  # Natural Language Toolkit library
from nltk.corpus import stopwords  # List of common English stopwords
from nltk.stem import PorterStemmer  # Stemming algorithm to reduce words to root forms

# Download English stopwords dataset quietly without verbose logs
nltk.download("stopwords", quiet=True)


class InformationRetrievalSystem:
    # Initialize the IR system with a list of raw documents
    def __init__(self, documents):
        # Store the original documents list
        self.documents = documents
        # Initialize inverted index mapping each stemmed token to a list of matching doc IDs
        self.index = defaultdict(list)
        # Load English stopwords into a set for fast lookup
        self.stop_words = set(stopwords.words("english"))
        # Create a PorterStemmer instance
        self.stemmer = PorterStemmer()
        # Build the inverted index immediately upon initialization
        self.build_index()

    # Clean, filter stopwords, and stem a piece of text into tokens
    def preprocess(self, text):
        # Lowercase text and extract word tokens (letters/digits/underscores)
        tokens = re.findall(r"\b\w+\b", text.lower())
        # Remove stopwords and stem each remaining token
        tokens = [
            self.stemmer.stem(word) for word in tokens if word not in self.stop_words
        ]
        # Return the list of processed tokens
        return tokens

    # Populate the inverted index from all documents
    def build_index(self):
        # Iterate through documents with 0-based document IDs
        for doc_id, text in enumerate(self.documents):
            # Preprocess the current document into stemmed tokens
            tokens = self.preprocess(text)
            # Loop over unique tokens so each doc_id is recorded once per token
            for token in set(tokens):
                # Append this document ID to the token's posting list
                self.index[token].append(doc_id)

    # Search for documents containing all terms in the query (Boolean AND)
    def search(self, query):
        # Preprocess the query using the same pipeline as documents
        tokens = self.preprocess(query)
        # Return an empty list if no searchable tokens remain
        if not tokens:
            return []
        # Start candidate document set with postings for the first query token
        result_docs = set(self.index.get(tokens[0], []))
        # Intersect with posting lists of remaining query tokens
        for token in tokens[1:]:
            result_docs &= set(self.index.get(token, []))
        # Return matching document IDs sorted in ascending order
        return sorted(list(result_docs))


# Run sample test only when this script is executed directly
if __name__ == "__main__":
    # Define a sample corpus of four documents (IDs 0 to 3)
    docs = [
        "Python is programming language, Python is popular for data science",
        "Information retrieval is a field of cs",
        "stemming helps in information retrieval",
        "information retrieval stop word removal improves the efficiency",
    ]
    # Instantiate the IR system and build its index
    ir_system = InformationRetrievalSystem(docs)
    # Define a sample search query
    query1 = "Python Programming"
    # Execute search and print matching document IDs
    print("Query :", ir_system.search(query1))
