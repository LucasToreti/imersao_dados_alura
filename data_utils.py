import pandas as pd

# Carregar os dados
def carregar_dados(caminho):
    return pd.read_csv(caminho)

# Obter valores únicos das colunas selecionadas
def obter_valores(df, coluna):
    return sorted(df[coluna].unique())

# Filtar o df principal
def filtrar_df(df, anos, senioridade, contrato, remoto):
    return df[
        df['ano'].isin(anos) &
        df['senioridade'].isin(senioridade) &
        df['contrato'].isin(contrato) &
        df['remoto'].isin(remoto)
    ]

# Definir métricas principais (KPI)
def definir_kpis(df):
    if df.empty:
        return {
            'salario_medio': 0,
            'salario_maximo': 0,
            'total_registros': 0,
            'cargo_mais_frequente': ''
        }
    
    return {
        'salario_medio': df['usd'].mean(),
        'salario_maximo': df['usd'].max(),
        'total_registros': df.shape[0],
        'cargo_mais_frequente': df['cargo'].mode()[0]
    }

# --- Funções para os 4 gráficos ---
# Gráfico 1 - média dos salários por cargo
def media_salarial_cargo(df):
    return df.groupby('cargo')['usd'].mean().nlargest(10).sort_values(ascending=True).reset_index()

# Gráfico 3 - contar os valores remotos
def contar_valores_remotos(df):
    contagem = df['remoto'].value_counts().reset_index()
    contagem.columns = ['tipo_trabalho', 'quantidade']

    return contagem

# Gráfico 4 - calcula a média salarial do cargo Data Scientist por país
def calcular_media_data_scientist(df):
    df_data_scientist = df[df['cargo'] == 'Data Scientist']
    media_cargo = df_data_scientist.groupby('residencia_iso3')['usd'].mean().reset_index()

    return media_cargo

