# app.py

from fastapi import FastAPI
from pydantic import BaseModel

from mcps.local_mcp import get_local_person
from mcps.browser_mcp import fetch_celebrity_text

from llm_client import extract_hobbies

# -----------------------------------
# FastAPI App
# -----------------------------------

app = FastAPI(

    title="AI Hobby Extraction Agent",

    description=(
        "AI Agent using Local MCP + Browser MCP "
        "to extract hobbies/interests"
    ),

    version="1.0"
)

# -----------------------------------
# Request Model
# -----------------------------------

class ExtractHobbiesRequest(BaseModel):

    name: str

# -----------------------------------
# Single Extract-Hobbies Endpoint
# -----------------------------------

@app.post("/extract-hobbies")

def extract_hobbies_endpoint(request: ExtractHobbiesRequest):

    # -----------------------------------
    # Step 1: Check Fictional Person
    # -----------------------------------

    person = get_local_person(request.name)

    if person:

        context = ""

        for key, value in person.items():

            if key != "name":

                context += value + "\n"

        return extract_hobbies(
            person["name"],
            context
        )

    # -----------------------------------
    # Step 2: Check Celebrity (Wikipedia)
    # -----------------------------------

    context = fetch_celebrity_text(request.name)

    if context:

        return extract_hobbies(
            request.name,
            context
        )

    # -----------------------------------
    # Step 3: Unknown Person
    # -----------------------------------

    return {
        "message":
        f"'{request.name}' is not a fictional or celebrity person."
    }

# -----------------------------------
# Run Server
# -----------------------------------

if __name__ == "__main__":
    import uvicorn
    print("\n✨ Starting AI Hobby Extraction Agent...")
    print("📍 Server running at: http://127.0.0.1:8000")
    print("📚 API Docs available at: http://127.0.0.1:8000/docs\n")
    uvicorn.run(app, host="127.0.0.1", port=8000)