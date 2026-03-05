# resolvendo-codigos-py-copilot

Este projeto contém uma coleção de scripts Python simples desenvolvidos para resolver problemas básicos de entrada de dados e processamento. Cada script demonstra conceitos fundamentais de programação em Python, como entrada do usuário, manipulação de strings, operações matemáticas e tratamento de erros.

## Estrutura do Projeto

O projeto está organizado da seguinte forma:

- `README.md`: Este arquivo, contendo a descrição do projeto.
- `resolucoes-code/`: Pasta contendo os scripts Python.
  - `concat_dados.py`: Script para concatenar dois dados fornecidos pelo usuário.
  - `repet_txt.py`: Script para repetir uma string um número de vezes informado.
  - `ope_mat.py`: Script para realizar operações matemáticas simples entre dois números.

## Descrição dos Scripts

### 1. concat_dados.py
Este script solicita ao usuário dois dados (como strings) e os concatena em uma única string, separando-os por um espaço.

**Como executar:**
```bash
python resolucoes-code/concat_dados.py
```

**Exemplo de uso:**
- Entrada: "Olá" e "Mundo"
- Saída: "Resultado concatenado: Olá Mundo"

### 2. repet_txt.py
Este script solicita uma string e um número inteiro, e retorna a string repetida o número de vezes informado.

**Como executar:**
```bash
python resolucoes-code/repet_txt.py
```

**Exemplo de uso:**
- Entrada: "Olá" e 3
- Saída: "Resultado: OláOláOlá"

**Tratamento de erros:** Se o número não for um inteiro válido, exibe uma mensagem de erro.

### 3. ope_mat.py
Este script solicita dois números e uma operação matemática simples (+, -, *, /), calcula o resultado e o exibe.

**Como executar:**
```bash
python resolucoes-code/ope_mat.py
```

**Exemplo de uso:**
- Entrada: 5, 3, "+"
- Saída: "Resultado: 5 + 3 = 8"

**Tratamento de erros:** 
- Se um dos valores não for numérico, exibe erro.
- Para divisão, verifica se o divisor é zero e impede a operação.

## Pré-requisitos

- Python 3.x instalado no sistema.

## Como Executar os Scripts

1. Navegue até a pasta raiz do projeto.
2. Execute o script desejado usando o comando `python` seguido do caminho relativo do arquivo.

Exemplo:
```bash
cd /workspaces/resolvendo-codigos-py-copilot
python resolucoes-code/concat_dados.py
```

## Contribuição

Este projeto é uma coleção de exercícios simples. Sinta-se à vontade para adicionar mais scripts ou melhorar os existentes.

## Licença

Este projeto é de uso educacional e não possui licença específica.