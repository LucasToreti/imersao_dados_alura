# 📊 Dashboard de Análise de Salários na Área de Dados

Projeto desenvolvido durante a Imersão Dados com Python da Alura, com melhorias estruturais e refatoração de código.

Este dashboard permite analisar salários na área de dados por meio de filtros interativos e visualizações dinâmicas.

---

## 🚀 Como acessar o projeto

### 🌐 Versão Online

🔗 Deploy no Streamlit Cloud:  
[Dashboard Online](https://imersaodados-alura.streamlit.app/)

### 🖥️ Executar localmente

1️⃣ Clone o repositório:

```bash
git clone https://github.com/LucasToreti/imersao_dados_alura.git
```

2️⃣ Entre na pasta do projeto:

```bash
cd imersao_dados_alura
```

3️⃣ Instale as dependências:

```bash
pip install -r requirements.txt
```

4️⃣ Execute o projeto:

```bash
streamlit run app.py
```

---

## 🛠 Tecnologias utilizadas

- Python
- Pandas
- Plotly
- Streamlit
- Git e GitHub

---

## 📈 Funcionalidades

- Filtro por ano
- Filtro por senioridade
- Filtro por tipo de contrato
- Filtro por modalidade de trabalho (remoto/presencial)
- KPI de salário médio
- KPI de salário máximo
- Cargo mais frequente
- Top 10 cargos por média salarial
- Distribuição de salários

---

## 🔧 Melhorias implementadas além do curso

O projeto foi refatorado para aplicar boas práticas de organização e estruturação de código:

- Separação da lógica de dados em um módulo `data_utils`
- Criação de funções reutilizáveis para filtros e KPIs
- Organização modular do projeto
- Código mais limpo e escalável
- Estrutura pronta para deploy

---

## 📁 Estrutura do Projeto

```
imersao_dados_alura/
│
├── app.py
├── data_utils.py
├── requirements.txt
├── dataframe-final-imersao.csv
├── README.md
└── .gitignore
```

---

## 👨‍💻 Autor

Desenvolvido por Lucas Toreti  
Projeto com foco em análise de dados, organização de código e boas práticas com Git.