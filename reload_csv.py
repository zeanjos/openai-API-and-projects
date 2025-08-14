import pandas as pd
import sqlite3

# 1. Carregar o DataFrame
# (Use a solução que funcionou para você, com encoding e/ou on_bad_lines)
try:
    df = pd.read_csv('indicadores.csv', encoding='cp1252', on_bad_lines='skip')
except pd.errors.ParserError:
    df = pd.read_csv('indicadores.csv', encoding='cp1252', engine='python', on_bad_lines='skip')


# 2. Criar uma conexão com o banco de dados
# O arquivo 'indicadores.db' será criado se não existir.
conn = sqlite3.connect('indicadores.db')

# 3. Salvar o DataFrame no banco de dados
# O método to_sql() cria a tabela e insere os dados.
# 'replace' apaga a tabela se ela já existir e cria uma nova.
# 'if_exists' pode ser 'fail' (padrão), 'replace' ou 'append'.
df.to_sql('indicadores_tabela', conn, if_exists='replace', index=False)

# 4. Fechar a conexão
conn.close()

print("Dados do CSV salvos com sucesso em indicadores.db!")