from langchain.agents import Tool, AgentExecutor, LLMSingleActionAgent
from langchain.prompts import StringPromptTemplate
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.schema import AgentAction, AgentFinish
from typing import List, Union, Dict, Any
import os
from dotenv import load_dotenv
import re

# Load environment variables
load_dotenv()

# Initialize the LLM
llm = ChatOpenAI(
    temperature=0,
    model="gpt-3.5-turbo",
    openai_api_key=os.getenv("OPENAI_API_KEY")
)

# Define the tools
def check_grammar(text: str) -> str:
    prompt = """You are an English grammar expert. Your task is to check and correct the grammar of the given text.

Text to check: {text}

Please analyze the text and provide:
1. Grammar corrections
2. Explanation of the corrections
3. Suggestions for improvement

Your response should be in the following format:
Corrections: [list of corrections]
Explanation: [detailed explanation]
Suggestions: [improvement suggestions]"""

    chain = LLMChain(llm=llm, prompt=StringPromptTemplate(template=prompt))
    return chain.run(text=text)

def translate_to_chinese(text: str) -> str:
    prompt = """You are a professional translator. Your task is to translate the given English text to Chinese.

English text: {text}

Please provide:
1. The Chinese translation
2. Any cultural notes or context that might be important

Your response should be in the following format:
Translation: [Chinese translation]
Notes: [cultural or contextual notes if any]"""

    chain = LLMChain(llm=llm, prompt=StringPromptTemplate(template=prompt))
    return chain.run(text=text)

# Define the tools
tools = [
    Tool(
        name="Grammar Checker",
        func=check_grammar,
        description="Use this tool to check and correct English grammar. Input should be English text."
    ),
    Tool(
        name="Translator",
        func=translate_to_chinese,
        description="Use this tool to translate English text to Chinese. Input should be English text."
    )
]

# Define the agent prompt template
class AgentPromptTemplate(StringPromptTemplate):
    template = """You are an AI language assistant that can help with English text. You have access to the following tools:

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
    print("Welcome to the AI Language Assistant!")
    print("You can ask me to check grammar or translate text to Chinese.")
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
        user_input = input("\nYour request: ")
        if user_input.lower() == 'quit':
            break
            
        try:
            result = agent_executor.run(user_input)
            print("\nResult:")
            print(result)
        except Exception as e:
            print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main() 