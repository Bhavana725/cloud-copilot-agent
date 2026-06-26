import json
import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

db = chromadb.PersistentClient(
    path="chroma"
)

collection = db.get_or_create_collection(
    "incidents"
)

with open(
    "data/clean/incidents.json"
) as f:

    incidents = json.load(f)

docs = []

for row in incidents[:1000]:

    docs.append(
        f"""
timestamp:{row['timestamp']}
user:{row['user']}
action:{row['action']}
resource:{row['resource']}
details:{row['details']}
"""
    )

vectors = model.encode(
    docs,
    show_progress_bar=True
)

collection.add(

    ids=[
        str(i)
        for i
        in range(
            len(docs)
        )
    ],

    documents=docs,

    embeddings=[
        x.tolist()
        for x
        in vectors
    ]
)

print("DONE")
