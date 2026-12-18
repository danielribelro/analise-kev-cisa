# Análise do Catálogo KEV da CISA

Análise exploratória em Python (pandas) do catálogo **Known Exploited Vulnerabilities (KEV)** da CISA, que lista vulnerabilidades com exploração comprovada na prática.

Este projeto complementa o [Monitor de Vulnerabilidades](https://github.com/danielribelro/vuln-monitor): o monitor mostra o **estado atual** do catálogo, e esta análise investiga **tendências e padrões**.

## Perguntas que o projeto responde
1. Quantas vulnerabilidades o catálogo tem e de que período?
2. As adições por mês estão subindo ou caindo?
3. Quais fornecedores e produtos aparecem mais?
4. Qual a proporção usada em campanhas de ransomware e como isso mudou por ano?
5. Quais tipos de falha (CWE) mais se repetem?
6. Qual o prazo que a CISA dá para corrigir e ele mudou com o tempo?

## Dados
- **Fonte:** [Catálogo KEV da CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) (JSON público)
- **Baixado em:** [DD/MM/AAAA]
- **Versão do catálogo:** [catalogVersion]
- **Total:** [N] CVEs, adicionadas entre [data inicial] e [data final]

## Ferramentas
- **Python** (pandas, matplotlib)
- **Jupyter Notebook** no VS Code
- **Git e GitHub**

## Estrutura
```
├── baixar_dados.py     # baixa o JSON da CISA
├── analise_kev.ipynb   # notebook com a análise
├── kev.json            # dados baixados
└── graficos/           # imagens geradas
```

## Como executar
```bash
pip install pandas matplotlib requests ipykernel
python baixar_dados.py
```
Depois abra `analise_kev.ipynb` e execute as células em ordem.

## Principais resultados
- **Volume:** [N] CVEs no catálogo, com [ano de maior volume] como o ano com mais adições ([X] CVEs).
- **Tendência mensal:** [descreva: picos, queda, estabilidade, e em que mês].
- **Fornecedores:** [fornecedor 1] lidera com [X]% das CVEs, seguido de [fornecedor 2] ([Y]%) e [fornecedor 3] ([Z]%).
- **Produtos:** [produto mais frequente] aparece [X] vezes.
- **Ransomware:** [X] CVEs ([Y]%) têm uso conhecido em campanhas de ransomware. [Descreva se o percentual sobe ou cai ao longo dos anos.]
- **Falhas (CWE):** [CWE mais comum] é a mais frequente, com [X] CVEs.
- **Prazo para corrigir:** mediana de [X] dias. [Descreva se mudou ao longo dos anos.]

## Gráficos
![Adições por mês](graficos/adicoes_por_mes.png)
![Top fornecedores](graficos/top_fornecedores.png)
![Ransomware por ano](graficos/ransomware_por_ano.png)
![Top CWEs](graficos/top_cwes.png)

## Qualidade dos dados
- Valores ausentes: [resumo do `isna().sum()`]
- CVEs duplicadas: [N]
- O mês atual foi removido da série mensal por estar incompleto.

## Limitações
- O catálogo só inclui vulnerabilidades que a CISA confirmou como exploradas, então não representa todas as vulnerabilidades existentes.
- A data de adição reflete quando a CISA catalogou, não quando a exploração começou.
- O campo de ransomware pode ser atualizado depois da adição, então os percentuais mudam com o tempo.
- Os números dependem da data do download.

## Aprendizados
- Carregar JSON aninhado em DataFrame e tratar datas
- Séries temporais com `resample`
- Agrupamentos, contagens e `explode` para listas (CWE)
- Atenção a períodos incompletos ao interpretar tendências