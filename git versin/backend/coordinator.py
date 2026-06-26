from evidence_agent import (
    investigate
)

from timeline_agent import (
    build_timeline
)

from rca_agent import (
    analyze
)


MAX_EVENTS = 3
MAX_CHARS = 300


def shorten(
    rows
):

    out = []

    for r in rows:

        out.append(

            r[
                :MAX_CHARS
            ]

        )

    return out


def run(
    incident
):

    evidence = (
        investigate(
            incident
        )
    )


    evidence = evidence[
        :MAX_EVENTS
    ]


    timeline = (
        build_timeline(
            evidence
        )
    )


    timeline = shorten(
        timeline
    )


    report = (
        analyze(
            timeline
        )
    )


    return {

        "evidence":
        evidence,

        "timeline":
        timeline,

        "report":
        report

    }
