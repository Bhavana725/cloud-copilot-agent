from datetime import datetime


def build_timeline(
    evidence
):

    rows = []

    for e in evidence:

        text = e["event"]

        try:

            ts = (
                text
                .split(
                    "timestamp:"
                )[1]
                .split(
                    "\n"
                )[0]
                .strip()
            )

            dt = datetime.strptime(
                ts,
                "%Y%m%d %H:%M:%S"
            )

            rows.append(
                (
                    dt,
                    text
                )
            )

        except:

            pass


    rows.sort(
        key=lambda x:
        x[0]
    )

    return [

        x[1]

        for x

        in rows

    ]
