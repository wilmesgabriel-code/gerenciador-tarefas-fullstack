# 📝 Gerenciador de Tarefas Full-Stack

Aplicação web completa para gerenciamento de tarefas com categorias e controle de pendências, desenvolvida para praticar conceitos de **Back-End**, **APIs REST** e **Banco de Dados Relacional**.

## 🚀 Tecnologias Utilizadas
- **Back-End:** Python 3 + Flask
- **Banco de Dados:** SQLite (SQL puro: `CREATE TABLE`, `SELECT`, `INSERT`, `UPDATE`, `DELETE`)
- **Front-End:** HTML5, CSS3 e JavaScript (`Fetch API`)

## ⚙️ Funcionalidades
- Cadastro de tarefas com seleção de categoria (`Escola`, `Estudos TI`, `Pessoal`)
- Listagem dinâmica com contador de tarefas pendentes
- Marcação de tarefas como concluídas (`UPDATE`)
- Exclusão de tarefas (`DELETE`)
- Persistência de dados em arquivo SQLite (`banco.db`)

## ▶️ Como executar o projeto
1. Instale o Flask:
   ```bash
   pip install flask
   ```
2. Inicie o servidor:
   ```bash
   python main.py
   ```
3. Acesse no navegador: `http://localhost:8080`
