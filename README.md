# Desafio – Banco Digital (Trilha Python DIO)

Sistema de terminal para operações bancárias e cadastro de clientes/contas, seguindo as regras da DIO. Foco em modularização, assinaturas de função (positional-only / keyword-only) e regras de negócio simples.

## 🔧 Requisitos
- Python **3.10+**
- Sistema operacional qualquer (Linux/macOS/Windows)

## ▶️ Como executar
1. Salve o código em `main.py`.
2. No terminal, execute:
   ```bash
   python main.py
   ```
3. Use o menu interativo.

## 🧭 Menu
- `[d]` Depositar  
- `[s]` Sacar  
- `[e]` Extrato  
- `[u]` Criar usuário (cliente)  
- `[n]` Criar conta corrente  
- `[l]` Listar contas  
- `[q]` Sair

## ✨ Funcionalidades
- **Depósito** (positional-only): atualiza saldo e extrato.
- **Saque** (keyword-only): valida saldo, limite por operação e limite de saques.
- **Extrato** (positional + keyword): imprime histórico e saldo.
- **Criar usuário**: impede CPF duplicado; normaliza CPF para apenas dígitos.
- **Criar conta**: agência fixa `0001`, número sequencial iniciando em `1`, vínculo por CPF.
- **Listar contas**: exibe agência, número e titular.

## 📐 Regras de negócio
- Limite por saque: `500.00`.
- Máximo de saques: `3` por sessão.
- Usuário:
  - Campos: `nome`, `data_nascimento`, `cpf`, `endereco`.
  - Endereço no formato: `logradouro, nro - bairro - cidade/UF`.
  - **CPF único** (armazenado apenas com dígitos).
- Conta:
  - `agencia = "0001"`.
  - `numero_conta` sequencial.
  - Um usuário pode ter **várias contas**; uma conta pertence a **um único** usuário.

## 🧩 Estrutura de dados (em memória)
- `usuarios: list[dict]`
  ```python
  {"nome", "data_nascimento", "cpf", "endereco"}
  ```
- `contas: list[dict]`
  ```python
  {"agencia": "0001", "numero_conta": int, "usuario": <dict de usuário>}
  ```
- `saldo: float`, `extrato: str`, `numero_saques: int`, `LIMITE_SAQUES: int`, `limite: float`

## 🧪 Fluxo de uso sugerido
1. `[u]` Criar usuário  
   - Ex.:  
     ```
     Nome: Maria Silva
     Data de nascimento: 01/01/1990
     CPF: 123.456.789-09
     Endereço: Rua A, 100 - Centro - São Paulo/SP
     ```
2. `[n]` Criar conta (informe o CPF do usuário)
3. `[d]` Depositar (ex.: `250`)
4. `[s]` Sacar (ex.: `100`)
5. `[e]` Extrato
6. `[l]` Listar contas

## 🧠 Assinaturas das funções (exigência da DIO)
- `depositar(saldo, valor, extrato, /)` → **positional-only**  
- `sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques)` → **keyword-only**  
- `exibir_extrato(saldo, /, *, extrato)` → **positional + keyword**

> Dica: os marcadores `/` e `*` vêm da **PEP 570** (positional-only e keyword-only).

## 🛡️ Validações principais
- Depósito/saque devem ser **> 0**.
- Saque falha se: **saldo insuficiente**, **valor > limite**, **limite de saques** atingido.
- CPF duplicado bloqueia criação de usuário.
- Criação de conta exige CPF existente.

## 📈 Próximos passos (opcional)
- Salvar dados em arquivo/SQLite.
- Vínculo de **múltiplas contas por usuário** com **saldos/extratos por conta**.
- Telas/menus separados por contexto (conta selecionada).
- Testes automatizados (pytest).

## 🧩 Estrutura de arquivos (sugestão)
```
.
├─ main.py          # script principal com menu e funções
└─ README.md        # este arquivo
```

## 📝 Licença
Uso educacional. Adapte livremente para seus estudos na DIO.
