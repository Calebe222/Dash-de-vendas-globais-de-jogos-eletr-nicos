# Game Sales Dashboard 🎮

Este projeto é um **Dashboard Interativo** desenvolvido em Python utilizando o framework **Dash**. O objetivo é realizar a análise e visualização de dados históricos de vendas globais de jogos eletrônicos, permitindo filtros temporais, segmentação por gênero e a alternância entre temas (claro/escuro).

## 🚀 Funcionalidades Principais

* **Análise Regional:** Gráficos de pizza integrados (subplots) que mostram o market share dos 5 principais jogos em cada região (América do Norte, Europa, Japão e Outras Regiões).
* **Ranking de Performance:** Gráfico de barras horizontais apresentando os 10 jogos com maior volume de vendas globais.
* **Tendência Temporal:** Gráfico de linha interativo com preenchimento (area chart) para visualizar a evolução das vendas ao longo dos anos.
* **KPIs de Destaque:** Indicadores dinâmicos que exibem o nome da **Editora (Publisher)** líder e do **Gênero** mais popular no intervalo de anos selecionado.
* **Filtros Dinâmicos:**
    * `RangeSlider`: Seleção precisa de intervalo de anos (1980 - 2017).
    * `RadioItems`: Filtragem por gênero de jogo específico.
* **Interface Responsiva:** Botão de alternância de temas (Theme Switcher) entre *Zephyr* (Claro) e *Solar* (Escuro).

## 🛠️ Tecnologias Utilizadas

* **[Dash](https://dash.plotly.com/):** Framework principal para a aplicação web.
* **[Plotly](https://plotly.com/python/):** Biblioteca para a criação de gráficos interativos.
* **[Pandas](https://pandas.pydata.org/):** Manipulação e tratamento de dados.
* **[Dash Bootstrap Components](https://dash-bootstrap-components.opensource.faculty.ai/):** Estruturação do layout com componentes Bootstrap.
* **[Dash Bootstrap Templates](https://github.com/AnnMarieW/dash-bootstrap-templates):** Gestão de temas claros e escuros.

## 📋 Pré-requisitos

Para executar este projeto, você precisará de:
* Python 3.8 ou superior.
* O arquivo de dados `vgsales.csv` na pasta raiz do projeto.

## 💻 Como Rodar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone <https://github.com/Calebe222/Dash-de-vendas-globais-de-jogos-eletr-nicos.git>
   cd GameSales