import os 
from langchain import hub
from langchain_openai import ChatOpenAI
from langchain.prompts import PrompTemplate
from langchain.agents import create_react_agent, Agent_Executor
from langchain_community.utilities.sql_database import SQLDatabase 
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get('OPENAI_API_KEY')

model = ChatOpenAI(model='gpt-4')

db = SQLDatabase.from_uri('sqlite:///ipca.db')

toolkit = SQLDatabaseToolkit(
    db=db,
    llm=model,
)

system_message = hub.pull('hwchase17/react')

agent = create_react_agent(
    llm=model,
    toolkit=toolkit.get_tools(),
    prompt=system_message,
)

agent_executor = Agent_Executor(
    agent=agent,
    tools=toolkit.get_tools(),
    verbose=True
)

prompt = '''
Use as ferramentas necessárias para responder perguntas relacionadas ao histórico de mulheres e homens ao longo dos anos.
Responda tudo em português Brasileiro.
Perguntas> {question}'''