from dotenv import load_dotenv

load_dotenv()
import observability
from llama_index.core import (
    VectorStoreIndex,
    SimpleDirectoryReader,
    StorageContext
)

from llama_index.vector_stores.postgres import (
    PGVectorStore
)

from llama_index.embeddings.openai import (
    OpenAIEmbedding
)

print("Loading PDFs...")

documents = SimpleDirectoryReader(
    "./policies"
).load_data()


from llama_index.core import Document

# CLEAN + DEDUPLICATE
cleaned_documents = []

seen_texts = set()

for doc in documents:

    text = doc.text

    # REMOVE EMPTY LINES
    text = "\n".join(
        line.strip()
        for line in text.splitlines()
        if line.strip()
    )

    # REMOVE EXTRA SPACES
    text = " ".join(text.split())

    # SKIP EMPTY
    if not text:
        continue

    # SKIP DUPLICATES
    if text in seen_texts:
        continue

    seen_texts.add(text)

    # CREATE NEW CLEAN DOCUMENT
    cleaned_doc = Document(
        text=text,
        metadata=doc.metadata
    )

    cleaned_documents.append(cleaned_doc)

documents = cleaned_documents

print(f"Cleaned unique documents: {len(documents)}")

print(f"Loaded {len(documents)} documents")

# CONNECT TO POSTGRES
vector_store = PGVectorStore.from_params(
    database="xrm360",
    host="localhost",
    password="Iwork%40here123",
    port=5432,
    user="postgres",
    table_name="policy_vectors",
    embed_dim=1536
)

# STORAGE CONTEXT
storage_context = StorageContext.from_defaults(
    vector_store=vector_store
)

# OPENAI EMBEDDING MODEL
embed_model = OpenAIEmbedding(
    model="text-embedding-3-small"
)

print("Creating embeddings and storing to pgvector...")

# CREATE INDEX
index = VectorStoreIndex.from_documents(
    documents,
    storage_context=storage_context,
    embed_model=embed_model
)

print("Done!")

# ENTERPRISE RETRIEVER
query_engine = index.as_query_engine(
    similarity_top_k=3
)

# # TEST QUERY
# nodes = retriever.retrieve(
#     "Can I expense a $120 dinner?"
# )

# print("\nRetrieved Policy Chunks:\n")

# for node in nodes:
#     print(node.text)
#     print("\n------------------\n")