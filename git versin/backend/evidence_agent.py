from pathlib import Path
import chromadb


ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)


db = chromadb.PersistentClient(

    path=str(
        ROOT / "chroma"
    )

)


print(
    db.list_collections()
)


collection = db.get_collection(
    "incidents"
)



def investigate(
    incident,
    source="incidents"
):

    collection = (
        db.get_collection(
            source
        )
    )

    result = collection.query(

        query_texts=[
            incident
        ],

        n_results=5

    )

    return [

        {
            "event": x
        }

        for x in result[
            "documents"
        ][0]
    ]
