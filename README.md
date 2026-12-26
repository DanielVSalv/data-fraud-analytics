# Fraud Analytics — Detecção e Priorização

Projeto de dados para investigação de fraude, com geração de dados sintéticos, regras explicáveis,
ranking de risco e painel operacional.

## Objetivos
- Identificar padrões associados a fraude.
- Combinar regras explicáveis em um score de risco.
- Priorizar casos para investigação.
- Explicar decisões com auditoria e estatísticas por canal.

## Executar
```bash
pip install -r requirements.txt
python src/generate_data.py
python src/fraud_analysis.py
streamlit run src/dashboard.py
```
