# llm_client.py

import os
import json

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(

    api_key=os.getenv("GROQ_API_KEY")
)

def extract_hobbies(name, context):

    prompt = f"""
    Extract ONLY hobbies/interests
    from the given context.

    Ignore:
    - education
    - work
    - achievements
    - awards
    - skills

    Return ONLY a JSON array.

    Do not use markdown.
    Do not use code blocks.

    Example:
    [
      "Photography",
      "Travel"
    ]

    Context:
    {context}
    """

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[

            {
                "role": "system",

                "content":
                "You extract hobbies only."
            },

            {
                "role": "user",

                "content": prompt
            }
        ],

        temperature=0
    )

    result = response.choices[0].message.content

    # -----------------------------------
    # Remove Markdown
    # -----------------------------------

    cleaned_result = (

        result
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )

    # -----------------------------------
    # Convert to Python List
    # -----------------------------------

    try:

        hobbies = json.loads(cleaned_result)

        return {

            "name": name,

            "hobbies_interests": hobbies
        }

    except Exception as e:

        return {

            "name": name,

            "error": str(e),

            "raw_response": result
        }