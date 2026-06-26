import chromadb

db = chromadb.PersistentClient(
    path="chroma"
)

collection = db.get_collection(
    "incidents"
)

queries = [

    "mysql query",

    "database connection",

    "user login"

]


for q in queries:

    print("\n")
    print("="*60)

    print("QUERY:", q)

    result = collection.query(

        query_texts=[q],

        n_results=3

    )

    docs = result[
        "documents"
    ][0]

    for i, d in enumerate(docs):

        print("\n---")

        print(i+1)

        print(d[:500])
