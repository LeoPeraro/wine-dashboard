# Análise Interativa da Qualidade de Vinhos

##  Introdução

Este projeto tem como objetivo analisar a qualidade de vinhos com base em características físico-químicas, utilizando técnicas de análise exploratória de dados e visualização interativa.

O dataset utilizado foi o **Wine Quality Dataset**, disponível no UCI Machine Learning Repository. Ele foi escolhido por possuir variáveis numéricas relevantes que permitem identificar padrões e relações entre os atributos do vinho e sua qualidade.

---

##  Dataset

- Fonte: UCI Machine Learning Repository  
- Tipo de dados: Numéricos  
- Variável alvo: `quality`  
- Quantidade de atributos: 11 variáveis explicativas  

O dataset contém informações como:
- Acidez
- Teor alcoólico
- pH
- Densidade
- Sulfatos, entre outros


## Metodologia e Ferramentas

Foram utilizadas as seguintes tecnologias:

- **Python**
- **Pandas** (manipulação de dados)
- **Plotly** (visualização de dados)
- **Streamlit** (criação do dashboard interativo)

Etapas do projeto:

1. Coleta do dataset
2. Análise exploratória dos dados (EDA)
3. Criação de visualizações
4. Desenvolvimento do dashboard interativo


## Visualizações

O dashboard possui três tipos principais de gráficos:

### Histograma
Utilizado para visualizar a distribuição de uma variável selecionada pelo usuário, permitindo identificar a frequência dos valores.

### Gráfico de Dispersão
Mostra a relação entre o teor alcoólico e a qualidade do vinho, permitindo identificar padrões e tendências.

### Mapa de Calor (Heatmap)
Apresenta a correlação entre todas as variáveis do dataset, facilitando a identificação de relações fortes entre os atributos.

---

## Insights Obtidos

A partir da análise dos dados, foram identificados alguns padrões importantes:

- Vinhos com maior teor alcoólico tendem a apresentar melhor qualidade.
- A maioria dos vinhos analisados possui qualidade entre 5 e 6.
- Algumas variáveis apresentam forte correlação, como densidade e álcool.
- Certas características químicas influenciam diretamente na avaliação da qualidade.


## Dashboard Interativo

O dashboard permite:

- Filtrar os dados por qualidade mínima
- Selecionar variáveis para análise
- Visualizar gráficos dinâmicos e interativos


##  Conclusão

O projeto demonstrou como a análise exploratória de dados pode ser utilizada para extrair insights relevantes a partir de um conjunto de dados.

A utilização de um dashboard interativo facilita a compreensão das relações entre variáveis, tornando a análise mais intuitiva e acessível.

---

##  Como Executar o Projeto

1. Clone o repositório:
bash
git clone <seu-repositorio>

2. Instale as dependências:
bash
pip install streamlit plotly pandas

3. Execute o dashboard:
bash
streamlit run app.py