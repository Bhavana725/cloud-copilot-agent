from evidence_agent import investigate
from timeline_agent import build_timeline
from rca_agent import analyze


query = input(
    "Incident: "
)

evidence = investigate(
    query
)

timeline = build_timeline(
    evidence
)

report = analyze(
    timeline
)

print()

print(
    report
)
