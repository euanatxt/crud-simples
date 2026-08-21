# Tarefas CRUD

Gerenciador de tarefas em Python com menu interativo no terminal, usando SQLite para armazenar os dados de forma permanente.

## Como funciona

O programa mostra um menu com 5 opções:

1. Adicionar tarefa
2. Listar tarefas
3. Marcar tarefa como concluída
4. Apagar tarefa
5. Sair

Todos os dados ficam salvos num banco SQLite local (`tarefas.db`), então as tarefas continuam lá mesmo depois de fechar e abrir o programa de novo.

## Tecnologias

- Python
- SQLite (biblioteca `sqlite3`, nativa do Python)

## Como rodar

\`\`\`
python tarefas.py
\`\`\`

## Operações CRUD implementadas

- **Create**: adicionar nova tarefa
- **Read**: listar todas as tarefas com status (Pendente/Concluída)
- **Update**: marcar tarefa como concluída
- **Delete**: apagar tarefa por ID
