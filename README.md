# Cloud Incident Co‑Pilot — Multi‑Agent Security Investigation Assistant

 
Project overview
----------------
Cloud Incident Co‑Pilot is a multi‑agent system designed to automate and explain cloud incident investigations. Specialized, collaborating agents orchestrate retrieval, analysis, enrichment, and remediation tasks over security events to produce evidence‑backed findings and recommended actions. The approach emphasizes structured reasoning, tool execution, and an auditable chain of evidence rather than single‑prompt answers.

Important — repository contents & authenticity
----------------------------------------------
This repository contains the official BOTS v3 dataset documentation and LICENSE. It does NOT include the Cloud Incident Co‑Pilot source code, UI, or agent implementations. The README below documents the project concept, how the BOTS v3 dataset was used in development, and provides a concise, reproducible guide to build the full stack (export → embeddings → vector DB → agents → API/UI).

Dataset used in development
---------------------------
- Name: BOTS v3 (Boss of the SOC) — realistic, pre-indexed Splunk dataset  
- Download: https://botsdataset.s3.amazonaws.com/botsv3/botsv3_data_set.tgz  
- MD5: d7ccca99a01cff070dff3c139cdc10eb  
- Install: untar into `$SPLUNK_HOME/etc/apps`, restart Splunk, then query `index=botsv3 earliest=0`

Key features / key points
-------------------------
- Multi‑agent orchestration: retrieval, analyst, enrichment, and orchestrator agents with clear responsibilities.
- Explainability: agents persist intermediate reasoning, evidence and tool outputs to create an auditable investigation trace.
- Retrieval‑augmented workflows: export from Splunk → preprocess → embeddings → vector store → retrieval → RAG analysis.
- Tool integrations: Splunk export, threat‑intel lookups, enrichment services, ticketing/alerting integrations (webhooks).
- Modular & testable: agents can be deployed as microservices or components; orchestration controls handoffs and retries.
- Realistic data: developed and validated on the BOTS v3 dataset; may contain offensive language — use with discretion.

High‑level architecture
-----------------------
1. Splunk (data source) — BOTS v3 installed and searchable.  
2. Export layer — Splunk REST API or SDK exports events (NDJSON/CSV) for external processing.  
3. Preprocessing & chunking — normalize timestamps, trim and clean _raw event text, group events into documents.  
4. Embeddings — convert documents into vector embeddings (OpenAI or local embedding model).  
5. Vector store — FAISS / Chroma / Weaviate / Pinecone for similarity search.  
6. Agent layer:
   - Retrieval Agent: fast vector lookups and context selection.
   - Analyst Agent: evidence synthesis, IOC extraction, timeline building.
   - Enrichment Agent(s): external lookups (VirusTotal, WHOIS, IP enrichments).
   - Orchestrator Agent: manages workflows, aggregates evidence, triggers actions.
7. API & UI — FastAPI for programmatic access and optional UI (Streamlit or React) for analysts.

Minimal reproducible pipeline (concise examples)
-----------------------------------------------
These snippets are conceptual examples to reproduce the pipeline. Replace placeholders with your credentials, paths, and chosen providers.

1) Export events from Splunk (concept)
```
curl -k -u username:password \
  'https://localhost:8089/services/search/jobs/export' \
  --data-urlencode 'search=search index=botsv3 earliest=0 | table _time host sourcetype source _raw' \
  -o events.ndjson
```

2) Build embeddings and a FAISS index (Python, minimal)
```python
# Example deps: openai, faiss-cpu, numpy
import json, numpy as np, faiss
from openai import OpenAI

client = OpenAI(api_key="OPENAI_API_KEY")

docs = []
with open("events.ndjson") as f:
    for line in f:
        obj = json.loads(line)
        docs.append(obj.get("_raw","")[:3000])  # trim long events

embs = []
for d in docs:
    resp = client.embeddings.create(model="text-embedding-3-small", input=d)
    embs.append(resp["data"][0]["embedding"])

arr = np.array(embs).astype("float32")
dim = arr.shape[1]
index = faiss.IndexFlatL2(dim)
index.add(arr)
faiss.write_index(index, "botsv3_index.faiss")
# Persist mapping: id -> event metadata (time, host, sourcetype, original id)
```

3) Simple retrieval + QA API (FastAPI conceptual)
```python
# Example deps: fastapi, uvicorn, faiss-cpu, openai, numpy
from fastapi import FastAPI
import faiss, numpy as np
from openai import OpenAI

app = FastAPI()
index = faiss.read_index("botsv3_index.faiss")
client = OpenAI(api_key="OPENAI_API_KEY")

def load_doc_by_id(i):
    # Implement mapping lookup from stored metadata/doc text
    return "event text for id " + str(i)

@app.get("/qa")
async def qa(query: str, k: int = 4):
    q = client.embeddings.create(model="text-embedding-3-small", input=query)["data"][0]["embedding"]
    D, I = index.search(np.array([q]).astype("float32"), k)
    contexts = [load_doc_by_id(i) for i in I[0]]
    prompt = "Using the contexts below, produce evidence-backed findings and remediation steps:\n\n" + "\n\n".join(contexts) + f"\n\nQuestion: {query}"
    res = client.responses.create(model="gpt-4o-mini", input=prompt)
    return {"answer": res.output_text}
```

Optional demo UI (Streamlit minimal)
-----------------------------------
Note: Streamlit is not included in this repository; add it in a separate repo or folder.
```python
# streamlit_app.py
import streamlit as st
import requests

st.title("Cloud Incident Co‑Pilot — QA Demo")
q = st.text_input("Enter a question about exported events")
if st.button("Ask"):
    r = requests.get("http://localhost:8000/qa", params={"query": q})
    st.json(r.json())
```

Multi‑agent orchestration (practical notes)
------------------------------------------
- Persist agent inputs, intermediate outputs, evidence references, and tool call results for full explainability.  
- Design agents as single‑responsibility components; orchestrator handles routing and retries.  
- Use message queues (RabbitMQ/Kafka) or HTTP for agent communication depending on latency and scaling needs.  
- Implement strict RBAC and scoped API keys for external tool integrations (threat intel, ticketing, enrichment).

What to add to this repository (recommended if you want the full project here)
--------------------------------------------------------------------------------
- requirements.txt or pyproject.toml with pinned dependencies  
- scripts/export_splunk.py — Splunk export examples using SDK  
- scripts/embed_index.py — embeddings + vector store builder  
- api/ — FastAPI scaffold, endpoints, and mapping store  
- ui/ — optional Streamlit or React demo UI  
- agents/ — scaffolded agent modules and orchestrator example  
- tests/ — unit and integration tests  
- CONTRIBUTING.md and SECURITY.md

Security & data handling
------------------------
- Do NOT commit secrets or credentials. Use .env templates and secrets managers.  
- Sanitize and anonymize data as required by policy before sharing.  
- Monitor and pin dependencies for CVE vulnerabilities.

Authors & license
-----------------
Original dataset authors: Ryan Kovar, David Herrald, James Brodsky, John Stoner, Jim Apger, David Veuve, Lily Lee, Matt Valites. License details are included in the repository LICENSE file.

Next steps I can take for you
-----------------------------
- Commit this README to your fork or a repo you own — provide owner/repo and I will push it.  
- Generate scaffolding: requirements.txt, export & embed scripts, FastAPI scaffold, Streamlit demo, agent scaffolds — tell me which artifacts you want and the target repo.  
- Or, I can produce a ZIP with example scripts and a README for easy download.

Contact / support
-----------------
Open an issue in this repository for dataset questions. To have me scaffold and commit the Cloud Incident Co‑Pilot code (export, embeddings, vector DB, agents, API/UI), provide the target repository (owner/repo) and I will prepare and push the artifacts.
