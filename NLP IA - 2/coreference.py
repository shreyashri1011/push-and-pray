from fastcoref import FCoref  # Import FCoref model class from lowercase `fastcoref`

# Initialize the F-Coref model on CPU (use "cuda:0" if a compatible GPU is available)
model = FCoref(device="cpu")

# Sample multi-line text containing entities and pronouns to resolve
text = """
John when to the market.
He met sneha .
She spoke to john . """

# Run coreference prediction on a list of input texts
predictions = model.predict(texts=[text])

# Print the original text for reference
print("Original text:")
print(text)

# Print header before displaying coreference clusters
print("\nCoreference Clusters:")
# Extract coreference clusters as string lists for the first document (`preds[0]`)
clusters = predictions[0].get_clusters()

# Print each cluster list (each list groups mentions referring to the same entity)
for cluster in clusters:
    print(cluster)

# Print each group of coreferring mentions with a clear label
print("\nGrouped Entities:")
for cluster in clusters:
    print("same entity =", ", ".join(cluster))
