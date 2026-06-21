from langchain.agents import Tool, AgentExecutor, LLMSingleActionAgent
from langchain.prompts import StringPromptTemplate
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.schema import AgentAction, AgentFinish
from typing import List, Union, Dict, Any
import os
from dotenv import load_dotenv
import re
import json
from datetime import datetime

# Load environment variables
load_dotenv()

# Initialize the LLM
llm = ChatOpenAI(
    temperature=0,
    model="gpt-3.5-turbo",
    openai_api_key=os.getenv("OPENAI_API_KEY")
)
#web scraping tool
def web_to_text(url: str) -> str:
    prompt = """You are a web content extraction expert. Extract and format the main content from the given URL.

        URL: {url}

        Please provide:
        1. Main content of the webpage
        2. Key information
        3. Important data points

        Your response should be in the following format:
        Content: [main content]
        Key Information: [list of key points]
        Data Points: [list of important data]"""

    chain = LLMChain(llm=llm, prompt=StringPromptTemplate(template=prompt))
    return chain.run(url=url)
#analyse duplicate products like
def duplicate_products_analysis(text: str) -> str:
    prompt = """You are a product analysis expert. Analyze the given product information to identify and analyze duplicate products.

Product Information: {text}

Please provide:
1. List of Duplicate Products
2. Similarity Analysis
3. Potential Impact
4. Recommendations

Your response should be in the following format:
Duplicate Products: [list of duplicate products]
Similarity Analysis: [analysis of how products are similar]
Impact: [analysis of potential impact]
Recommendations: [list of recommendations]"""

    chain = LLMChain(llm=llm, prompt=StringPromptTemplate(template=prompt))
    return chain.run(text=text)


    prompt = """You are a business strategy expert. Analyze the given business situation and provide strategic recommendations.

Business Situation: {text}

Please provide:
1. Current Situation Analysis
2. Strategic Objectives
3. Action Plan
4. Resource Requirements
5. Implementation Timeline
6. Success Metrics

Your response should be in the following format:
Current Situation: [analysis]
Objectives: [list of objectives]
Action Plan: [detailed plan]
Resources Needed: [list of resources]
Timeline: [implementation timeline]
Success Metrics: [list of metrics]"""

    chain = LLMChain(llm=llm, prompt=StringPromptTemplate(template=prompt))
    return chain.run(text=text)

# Define the tools
tools = [
    Tool(
        name="Web Scraper",
        func=web_to_text,
        description="Use this tool to extract and format content from a webpage URL. Input should be a valid URL."
    ),
   
    Tool(
        name="Duplicate Products Analysis",
        func=duplicate_products_analysis,
        description="Use this tool to analyze product information and identify duplicate products. Input should the text of the webpage"
    )
]

# Define the agent prompt template
class AgentPromptTemplate(StringPromptTemplate):
    template = """You are an AI Business Analyst that can help with business analysis and strategy. You have access to the following tools:

{tools}

To use a tool, please use the following format:
Thought: Do I need to use a tool? Yes
Action: the_tool_name
Action Input: the_input_to_the_tool

When you have the final answer, use this format:
Thought: I know the final answer
Final Answer: the_final_answer

Begin!

Question: {input}
{agent_scratchpad}"""

    def format(self, **kwargs) -> str:
        tools_str = "\n".join([f"{tool.name}: {tool.description}" for tool in self.tools])
        kwargs["tools"] = tools_str
        return self.template.format(**kwargs)

# Define the output parser
def parse_output(llm_output: str) -> Union[AgentAction, AgentFinish]:
    if "Final Answer:" in llm_output:
        return AgentFinish(
            return_values={"output": llm_output.split("Final Answer:")[-1].strip()},
            log=llm_output,
        )
    
    regex = r"Action: (.*?)[\n]*Action Input: (.*)"
    match = re.search(regex, llm_output, re.DOTALL)
    if not match:
        return AgentFinish(
            return_values={"output": "I couldn't determine what to do. Please try again."},
            log=llm_output,
        )
    
    action = match.group(1).strip()
    action_input = match.group(2).strip()
    
    return AgentAction(tool=action, tool_input=action_input, log=llm_output)

def main():
    print("Welcome to the AI Business Analyst!")
    print("I can help you with:")
    print("1. Market Analysis")
    print("2. Financial Analysis")
    print("3. Competitor Analysis")
    print("4. Business Strategy")
    print("5. Duplicate Products Analysis")
    print("Type 'quit' to exit.")
    
    # Create the agent
    prompt = AgentPromptTemplate(tools=tools)
    agent = LLMSingleActionAgent(
        llm_chain=LLMChain(llm=llm, prompt=prompt),
        allowed_tools=[tool.name for tool in tools],
        stop=["\nObservation:"],
        handle_parsing_errors=True
    )
    agent_executor = AgentExecutor.from_agent_and_tools(
        agent=agent,
        tools=tools,
        verbose=True
    )
    
    while True:
        user_input = input("\nYour business question: ")
        if user_input.lower() == 'quit':
            break
            
        try:
            result = agent_executor.run(user_input)
            print("\nAnalysis Result:")
            print(result)
        except Exception as e:
            print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main() 