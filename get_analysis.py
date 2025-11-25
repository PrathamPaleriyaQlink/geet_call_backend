import os
from dotenv import load_dotenv
from openai import OpenAI
import json
from prompt.call_analysis_prompt import x_bucket_prompt

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
openai_client = OpenAI(
    api_key=OPENAI_API_KEY
)


def get_call_analysis(transcribe: str):
    model = "gpt-4o-mini"
    instructions = x_bucket_prompt

    try:
        response = openai_client.responses.create(
            model=model,
            instructions=instructions,
            input=transcribe,
            text={
                "format": {
                    "type": "json_schema",
                    "name": "geetanjali_call_analysis",
                    "schema": {
                        "type": "object",
                        "properties": {
                            "Call_summary": { "type": "string" },
                            "Call_purpose": { "type": "string" },

                            "Follow_up_required": { "type": "boolean" },
                            "Follow_up_details": { "type": ["string", "null"] },

                            "Positives": { 
                                "type": "array", 
                                "items": { "type": "string" },
                                "minItems": 3,
                                "maxItems": 3
                            },

                            "Improvements": { 
                                "type": "array", 
                                "items": { "type": "string" },
                                "minItems": 3,
                                "maxItems": 3
                            },

                            "Marked_transcript": { "type": "string" },

                            "Summary": { "type": "string" },

                            "Total_Score": { "type": "integer", "minimum": 0, "maximum": 60 },

                            "Call_Label": { 
                                "type": "string",
                                "enum": ["Good", "Bad"]
                            },

                            "Individual_Scores": {
                                "type": "object",
                                "properties": {
                                    "Greeting_Opening": { "type": "integer", "minimum": 0, "maximum": 10 },
                                    "Experience_Understanding": { "type": "integer", "minimum": 0, "maximum": 10 },
                                    "Information_Clarity": { "type": "integer", "minimum": 0, "maximum": 10 },
                                    "Empathy_Tonality": { "type": "integer", "minimum": 0, "maximum": 10 },
                                    "Call_Flow_Control": { "type": "integer", "minimum": 0, "maximum": 10 },
                                    "Closing_Follow_Up": { "type": "integer", "minimum": 0, "maximum": 10 }
                                },
                                "required": [
                                    "Greeting_Opening",
                                    "Experience_Understanding",
                                    "Information_Clarity",
                                    "Empathy_Tonality",
                                    "Call_Flow_Control",
                                    "Closing_Follow_Up"
                                ],
                                "additionalProperties": False
                            }
                        },

                        "required": [
                            "Call_summary",
                            "Call_purpose",
                            "Follow_up_required",
                            "Follow_up_details",
                            "Positives",
                            "Improvements",
                            "Marked_transcript",
                            "Summary",
                            "Total_Score",
                            "Call_Label",
                            "Individual_Scores"
                        ],

                        "additionalProperties": False
                    }
                }
            }
        )

        print(response)
        return json.loads(response.output[0].content[0].text)
    except Exception as e:
        print(f"Analysis Error: {e}")
        raise e


if __name__ == "__main__":
    response = get_call_analysis(transcribe="""Speaker 0: नमस्कार.

Speaker 1: Hello.

Speaker 0: नमस्कार, गीतांजलि hospital से बात कर रही हूं.

Speaker 1: हां, बोलो जी.

Speaker 0: गीता जी के यहां से बात हो रही है ना?

Speaker 1: नहीं, उसका बेटा बोल रहा हूं.

Speaker 0: जी, patient admit है ना अभी कैसी है तबीयत उनकी? ठीक है. तबीयत ठीक है. अभी आप कौन बात कर रहे हैं? आपका शुभ नाम बता दीजिए.

Speaker 1: मैं उमेश बोल रहा हूं उनका बेटा.

Speaker 0: उमेश जी ना?

Speaker 1: हां. Sir, जानकारी देना चाह

Speaker 0: रही थी. गीतांजलि का helpline number है. किसी भी सुविधा, जानकारी, सुझाव के लिए आप इस number पर call कर सकते हैं, ठीक है sir? ठीक है. धन्यवाद sir.

ठीक है, ok.""")
    print(json.dumps(response, indent=2))
