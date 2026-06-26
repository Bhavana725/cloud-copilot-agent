from pathlib import Path
import json
import chromadb
from sentence_transformers import (
    SentenceTransformer
)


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

embedder = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def ingest(
    files,
    collection_name
):

    collection = (
        db.get_or_create_collection(
            collection_name
        )
    )

    docs = []

    ids = []

    n = 0


    for f in files:

        with open(
            f,
            "r",
            encoding="utf8",
            errors="ignore"
        ) as x:

            if str(f).endswith(
                ".json"
            ):

                rows = json.load(
                    x
                )

                for r in rows:

                    docs.append(
                        str(r)
                    )

                    ids.append(
                        str(n)
                    )

                    n += 1

            else:

                for line in x:

                    docs.append(
                        line
                    )

                    ids.append(
                        str(n)
                    )

                    n += 1


    emb = embedder.encode(
        docs
    ).tolist()


    collection.add(

        documents=docs,

        embeddings=emb,

        ids=ids

    )


    return collection_name
