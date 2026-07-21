import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_community.agent_toolkits.load_tools import load_tools
from langchain_classic.agents import initialize_agent, AgentType
load_dotenv()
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
def langchain_agent():
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5)
    tools = load_tools(["wikipedia", "llm-math"], llm=llm)
    agent = initialize_agent(
        tools=tools, 
        llm=llm, 
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, 
        verbose=True
    )
    result = agent.invoke({"input": "What is the average age of a dog? Multiply the age by 3"})
    print(result["output"])
if __name__ == "__main__":
    langchain_agent()