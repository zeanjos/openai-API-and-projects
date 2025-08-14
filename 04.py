import os
from dotenv import load_dotenv
from langchain import hub
from langchain.agents import Tool, create_react_agent, AgentExecutor
from langchain_community.tools import DuckDuckGoSearchResults
from langchain_experimental.utilities import PythonREPL 
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate

load_dotenv()
api_key = os.environ.get('OPENAI_API_KEY')

model = ChatOpenAI(model = 'gpt-3.5-turbo')

prompt = '''Como assistente financeiro, responda as perguntas feitas, responda em Português Brasileiro, dando dicas
pergunta: {question}'''

prompt_template = PromptTemplate.from_template(prompt)

python_repl = PythonREPL()
python_repl_tool = Tool(
    name= 'Python REPL',
    description= 'Um shell python. Use isso para executar código Python. Execute apenas códigos Python Válidos.'
                'Se Você precisar obter resultados, use "Print"'
                'Use para realizar cálculos financeiros necessários para responder às perguntas e dar dicas',
    func= python_repl.run
)

search = DuckDuckGoSearchResults()
ducktool = Tool(
    name = 'Busca DuckDuckGo',
    description='Você será um buscador, buque respostas corretas e úteis para dar dicas de economia e opções de investimentos.'
                'Você sempre deve pesquisar na internet as melhores dicas usando esta ferramenta, responda diretamente',

    func = search.run,
)

react_instructions = hub.pull('hwchase17/react')

tools = [python_repl_tool, ducktool]

agent = create_react_agent(
        llm=model,
        tools = tools,
        prompt=react_instructions,
)

agent_executor = AgentExecutor(
    agent = agent,
    tools = tools,
    verbose = True,
)

question = ''' Minha renda é de R$10000 por mês, o total de minhas despesas é de 8500 mais R$1000 de akygyel.
Quais dicas de investimento você me dá?
'''

output = agent_executor.invoke(
    {'input': prompt_template.format(question=question)}
)
print(output.get('output'))
