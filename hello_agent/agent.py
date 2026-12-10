from google.adk.agents import Agent  # the building block for every agent

# ADK looks for a variable named exactly "root_agent"
root_agent = Agent(
    name="hello_agent",                    # a short identifier, no spaces
    model="gemini-2.5-flash",              # the Gemini model it uses
    description="A friendly test agent for Campus Copilot.",
    instruction=(
        "You are a friendly assistant for college students. "
        "Answer in two sentences or fewer."
    ),
)