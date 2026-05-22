import os
from dotenv import load_dotenv

# --- Modern LangChain & Gemini Imports ---
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

# --- OFFICIAL CLASSIC IMPORTS (Lets you copy the video exactly!) ---
from langchain_community.agent_toolkits.load_tools import load_tools
from langchain_classic.agents import initialize_agent, AgentType

load_dotenv()

# ==========================================
# 1. PET NAME GENERATOR (Already Working!)
# ==========================================
def generate_pet_name(animal_type, pet_color):
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

    prompt_template_name = PromptTemplate(
        input_variables = ['animal_type', 'pet_color'],
        template = "I have a {animal_type} pet and I want a cool name for it, it is {pet_color} in color. Suggest me five cool names for my pet."
    )

    chain = prompt_template_name | llm
    response = chain.invoke({'animal_type': animal_type, 'pet_color': pet_color})

    return {
        "animal_type": animal_type,
        "pet_color": pet_color,
        "pet_name": response.content 
    }


# ==========================================
# 2. THE WIKIPEDIA & MATH AGENT (Exact Video Match!)
# ==========================================
def langchain_agent():
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5)
    
    # Load tools just like the video
    tools = load_tools(["wikipedia", "llm-math"], llm=llm)

    # IT WORKS AGAIN! You can use initialize_agent exactly like he does!
    agent = initialize_agent(
        tools=tools, 
        llm=llm, 
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, 
        verbose=True
    )
    
    # Run the exact prompt from the tutorial
    result = agent.invoke({"input": "What is the average age of a dog? Multiply the age by 3"})
    print(result["output"])


# ==========================================
# TEST RUNNER
# ==========================================
if __name__ == "__main__":
    # Test the agent out!
    langchain_agent()