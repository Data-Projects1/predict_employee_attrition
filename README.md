# Previsão da rotatividade de funcionários

![attrition](/img/employee.jpg "Employee Attrition")

Este projeto contempla o ciclo completo de um modelo de Machine Learning, baseado no método CRISP desde o entendimento do problema, limpeza de dados, exploração de dados (EDA), modelagem dos dados, treinamento e avaliação do modelo até a disponibilização de uma base de dados com base de prováveis respostas atrito entre os trabalhadores.

O modelo foi treinado utilizando o dataset train.csv, com o objetivo de prever a rotatividade de um funcionário.

O projeto aborda etapas importantes do ciclo CRISP-SP de um modelo de Machine Learning:

1. Questão de negócio
2. Entendimento do negócio
3. Coleta de dados
4. Limpeza de dados
5. Exploração de dados (EDA)
6. Modelagem de dados
7. Algoritmos de Machine Learning (treinamento de modelos de classificação)
8. Avaliação dos algoritmos (otimização de hiperparâmetros)
9. Exportação do modelo

## Estrutura das pastas

| Pasta            | Descrição                                                             |
| ---------------- | --------------------------------------------------------------------- |
| img              | Imagens utilizadas no projeto                                         |
| notebook         | Notebook com processo de análise de dados e desenvolviemnto do modelo |
| src              | Versionamento do python                                               |
| .gitignore       | Arquivos com dados a serem ignorados na publicação                    |
| README.md        | Documentação do projeto                                               |
| requirements.txt | Requisitos mínimos para executar o projeto                            |

## Análise curva ROC

A avaliação da análise será com base na área sob a curva ROC (Receiver Operating Characteristic), para avaliar o desempenho de modelos de classificação de satisfação de forma binária na comparação do cálculo de probabilidade prevista e o resultado observado através de modelos de Machine Learning como Logistic Regression, Random Forest, XGBoost e LightGBM.

### Problema de Negócio

O resultado deve fazer a previsão da probabilidade para a variável de rotatividade de funcionário.

#### Base de Dados

train.csv - conjunto de treinamento, com dados "attrition" como alvo.<br/>
test.csv - conjunto de teste, utilizado para prever probabilidade "attrition".<br/>
sample_submission.csv - arquivo de submissão de exemplo no formato correto.<br/>

[Kaggle - Predicting Employee Attrition](https://www.kaggle.com/competitions/playground-series-s6e12)

#### Campos de Dados

- id - ID que representa um funcionário do conjunto de teste;<br/>
- age - Idade do funcionário; <br/>
- job_level - Nível hierárquico; <br/>
- monthly_income - Renda mensal;<br/>
- stock_option_level - Nível de opção de ações;<br/>
- salary_hike_pct - Percentual de aumento salarial;<br/>
- years_at_company - Anos na empresa;<br/>
- total_working_years - Total de anos trabalhados;<br/>
- years_since_promotion - Anos desde a última promoção;<br/>
- num_prior_companies - Número de empresas anteriores;<br/>
- commute_minutes - Tempo de deslocamento em minutos;<br/>
- overtime_hours_per_week - Horas extras por semana;<br/>
- business_travel_days_per_year - Dias de viagem a trabalho por ano;<br/>
- training_hours - Horas de treinamento;<br/>
- manager_support_score - Pontuação de apoio do gestor;<br/>
- burnout_score - Índice de esgotamento profissional;<br/>
- engagement_score - Índice de engajamento;<br/>
- work_life_balance_score - Equilíbrio entre vida pessoal e profissional;<br/>
- performance_rating - Avaliação de desempenho;<br/>
- last_review_score - Nota da última avaliação;<br/>
- perceived_ai_job_risk - Percepção de risco da IA sobre o emprego;<br/>
- gender - Gênero;<br/>
- marital_status - Estado civil;<br/>
- education_level - Nível de escolaridade;<br/>
- department - Departamento;<br/>
- job_role - Cargo;<br/>
- work_mode - Modalidade de trabalho;<br/>
- uses_ai_tools_at_work - Uso de Inteligência Artificial no trabalho;<br/>
- attrition - Rotatividade do funcionário. <br/>
