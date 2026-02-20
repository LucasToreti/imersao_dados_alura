# --- Importação das bibliotecas que serão utilizadas ---
import streamlit as st
import plotly.express as px
import data_utils

# --- Configuração da Página ---
st.set_page_config(
    page_title='Dashboard de Salários da Área de Dados',
    page_icon='📋',
    layout='wide'
)

# --- Carregar os dados da planilha CSV ---
df = data_utils.carregar_dados('dataframe-final-imersao.csv')

# --- Criação da barra lateral para adicionar os filtros ---
st.sidebar.header('🔍 Filtros')

# --- Escolhendo as colunas que serão filtradas ---
# Obter valores da coluna "Ano"
anos_disponiveis = data_utils.obter_valores(df, 'ano')
# Inserir no streamlit
anos_para_filtrar = st.sidebar.multiselect(
    "Ano",
    anos_disponiveis,
    default=anos_disponiveis
)

# Obter valores da coluna "Senioridade"
senioridades_disponiveis = data_utils.obter_valores(df, 'senioridade')
# Inserir no streamlit
senioridades_para_filtrar = st.sidebar.multiselect(
    "Senioridade",
    senioridades_disponiveis,
    default=senioridades_disponiveis
)

# Obter valores da coluna "Contrato"
contratos_disponiveis = data_utils.obter_valores(df, 'contrato')
# Inserir no streamlit
contratos_para_filtrar = st.sidebar.multiselect(
    "Tipos de contrato",
    contratos_disponiveis,
    default=contratos_disponiveis
)

# Obter valores da coluna "Remoto"
tipos_trabalho_disponiveis = data_utils.obter_valores(df, 'remoto')
# Inserir no streamlit
tipos_trabalho_para_filtrar = st.sidebar.multiselect(
    "Modelos de trabalho",
    tipos_trabalho_disponiveis,
    default=tipos_trabalho_disponiveis
)

# --- Filtragem do DataFrame ---
# Filtrar o df principal para corresponder aos filtros selecionados
df_filtrado = data_utils.filtrar_df(
    df,
    anos_para_filtrar,
    senioridades_para_filtrar,
    contratos_para_filtrar,
    tipos_trabalho_para_filtrar
)

# --- Título e Conteúdo Principal ---
st.title('📋 Dashboard de Análise de Salários na Área de Dados')
st.markdown('Explore os dados de salários e outras informações de trabalhadores na área de dados dos últimos anos. Utilize os filtros à esquerda para melhorar sua análise!')

# --- Métricas Principais (KPIs) ---
# Título dessa sessão
st.subheader('Métricas gerais')

# Definir as métricas
kpis = data_utils.definir_kpis(df_filtrado)

# Inserir na página, separando-a em 4 colunas
col1, col2, col3, col4 = st.columns(4)
col1.metric('Salário médio (USD)', f'${kpis['salario_medio']:,.0f}')
col2.metric('Maior salário (USD)', f'${kpis['salario_maximo']:,.0f}')
col3.metric('Número total de registros', kpis['total_registros'])
col4.metric('Cargo mais frequente', kpis['cargo_mais_frequente'])

st.markdown('---')

# --- Análise visual, utilizando plotly ---
# Título dessa sessão
st.subheader('Gráficos para análise detalhada dos dados')

# Criar duas colunas agora, para depois criar mais duas
col_graf1, col_graf2 = st.columns(2)

# - Inserir os gráficos nas colunas -

# Gráfico 1: gráfico de barras que mostra os 10 maiores salários médios por cargo
with col_graf1:
    if not df_filtrado.empty:
        top_cargos = data_utils.media_salarial_cargo(df_filtrado)
        grafico_cargos = px.bar(
            top_cargos,
            x='usd',
            y='cargo',
            orientation='h',
            title='Top 10 cargos por salário médio',
            labels={'usd': 'Média salarial anual (USD)', 'cargo': ''}
        )
        grafico_cargos.update_layout(title_x=0.1, yaxis={'categoryorder': 'total ascending'})
        st.plotly_chart(grafico_cargos, use_container_width=True)
    else:
        st.warning('Nenhum dado para exibir no gráfico de cargos.')

# Gráfico 2: histograma que mostra a distribuição de salário por ano
with col_graf2:
    if not df_filtrado.empty:
        grafico_hist = px.histogram(
            df_filtrado,
            x='usd',
            nbins=30,
            title='Distribuição de salários anuais',
            labels={'usd': 'Faixa salarial (USD)', 'count': ''}
        )
        grafico_hist.update_layout(title_x=0.1)
        st.plotly_chart(grafico_hist, use_container_width=True)
    else:
        st.warning('Nenhum dado para exibir no histograma de distribuição')

# Criar as outras duas colunas da página para colocar mais dois gráficos. 
# Esses gráficos ficarão abaixo dos outros
col_graf3, col_graf4 = st.columns(2)

# - Inserir os gráficos nas colunas -

# Gráfico 3: gráfico de pizza que mostra os tipos de trabalho
with col_graf3:
    if not df_filtrado.empty:
        contagem_remoto = data_utils.contar_valores_remotos(df_filtrado)
        grafico_remoto = px.pie(
            contagem_remoto,
            names='tipo_trabalho',
            values='quantidade',
            title='Proporção dos tipos de trabalho',
            hole=0.5
        )
        grafico_remoto.update_traces(textinfo='percent+label')
        grafico_remoto.update_layout(title_x=0.1)
        st.plotly_chart(grafico_remoto, use_container_width=True)
    else:
        st.warning('Nenhum dado para exibir no gráfico dos tipos de trabalho')

# Gráfico 4: mapa que mostra a média salarial do cargo Data Scientist por país
with col_graf4:
    if not df_filtrado.empty:
        media_data_scientist_pais = data_utils.calcular_media_data_scientist(df)
        grafico_paises = px.choropleth(
            media_data_scientist_pais,
            locations='residencia_iso3',
            color='usd',
            color_continuous_scale='rdylgn',
            title='Salário médio de Cientista de Dados por país',
            labels={'usd': 'Salário médio (USD)', 'residencia_iso3': 'País'}
        )
        grafico_paises.update_layout(title_x=0.1)
        st.plotly_chart(grafico_paises, use_container_width=True)
    else:
        st.warning('Nenhum dado para exibir no gráfico de países')

# --- Tabela com todos os dados detalhados ---
st.subheader('Dados detalhados')
st.dataframe(df_filtrado)
