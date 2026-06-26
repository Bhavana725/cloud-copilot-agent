from pathlib import Path
import os

from groq import Groq
from dotenv import load_dotenv


ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)

ENV = (
    ROOT /
    ".env"
)


load_dotenv(
    ENV
)


api_key = os.getenv(
    "GROQ_API_KEY"
)


if not api_key:

    raise Exception(
        "GROQ_API_KEY missing"
    )


client = Groq(
    api_key=api_key
)

def analyze(
    timeline
):

    prompt = f"""
You are a Cloud Security Incident Investigator.

Analyze ONLY the supplied timeline.

Timeline:

{timeline}



INVESTIGATION RULES

1. Use ONLY evidence shown.

2. Ignore corrupted symbols,
noise,
extraction artifacts.

3. Never infer attacks without evidence.

4. Treat these as normally benign:

- SELECT 1
- COMMIT
- heartbeat queries
- DB health checks
- admin queries
- reconnect events

5. Treat these as suspicious ONLY if explicit:

- DROP
- DELETE
- ALTER
- privilege escalation
- credential access
- persistence
- exfiltration
- abnormal authentication



CONFIDENCE DEFINITION

Confidence means:

How confident you are in YOUR conclusion.

NOT attack probability.


Score guide:

0.0–0.3
very weak evidence

0.3–0.6
partial support

0.6–0.8
reasonable support

0.8–0.95
strong support

Never output 1.0



NORMAL ACTIVITY RULE

If evidence suggests expected behavior:

Root Cause:
Normal operational activity

Confidence:
0.6–0.9



INSUFFICIENT EVIDENCE RULE

If evidence cannot support
a conclusion:

Root Cause:
Insufficient evidence

Confidence:
0.3–0.5



Return EXACTLY:


Root Cause:


Evidence:
- bullet
- bullet


Confidence (0-1):


Recommendation:

"""



    result = (

        client.chat.completions.create(

            model=

            "llama-3.1-8b-instant",

            messages=[

                {

                    "role":

                    "user",

                    "content":

                    prompt

                }

            ],

            temperature=0.1,

            max_tokens=500

        )

    )


    return (

        result
        .choices[0]
        .message
        .content

    )
