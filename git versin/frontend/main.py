from pathlib import Path
import sys
import streamlit as st
import re


ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT / "backend"))
 
from coordinator import run
from upload_logs import ingest


st.set_page_config(
    page_title="Cloud Incident Co-Pilot",
    layout="wide"
)

st.title(
    "☁️ Cloud Incident Co-Pilot"
)

st.caption(
    "Multi-Agent Security Investigation Assistant"
)


incident = st.text_input(
    "Describe incident"
)
uploaded = st.file_uploader(

    "Upload logs",

    accept_multiple_files=True

)
if uploaded:

    if st.button(
        "Process Upload"
    ):

        temp = []

        for f in uploaded:

            p = (
                f"/tmp/{f.name}"
            )

            with open(
                p,
                "wb"
            ) as out:

                out.write(
                    f.getbuffer()
                )

            temp.append(
                p
            )


        collection = ingest(

            temp,

            "upload_1"

        )


        st.success(

            f"Stored in {collection}"

        )

if st.button("Investigate"):

    with st.spinner(
        "Investigating..."
    ):

        result = run(
            incident
        )

    report = result["report"]


    match = re.search(

        r"Confidence.*?([0-9]+\.[0-9]+|[0-9]+)",

        report,

        re.DOTALL

    )

    if match:

        conf = float(
            match.group(1)
        )

    else:

        conf = 0.6


    sev = (
        "LOW"
        if conf < 0.5
        else
        "MEDIUM"
        if conf < 0.8
        else
        "HIGH"
    )


    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Events",
        len(
            result["evidence"]
        )
    )

    c2.metric(
        "Confidence",
        conf
    )

    c3.metric(
        "Severity",
        sev
    )


    st.divider()


    st.subheader(
        "Root Cause Analysis"
    )

    st.write(
        report
    )


    st.divider()


    st.subheader(
        "Evidence"
    )

    for i, e in enumerate(
        result["evidence"]
    ):

        with st.expander(
            f"Event {i+1}"
        ):

            st.code(
                e["event"]
            )


    st.divider()


    st.subheader(
        "Timeline"
    )

    for t in result["timeline"]:

        st.text(
            t
        )
