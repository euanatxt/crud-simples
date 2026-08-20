import sqlite3
from selectors import SelectSelector

conexao = sqlite3.connect('tarefas.db')
cursor = conexao.cursor()

cursor.execute('CREATE TABLE IF NOT EXISTS tarefas(id INTEGER PRIMARY KEY, descricao TEXT, concluida INTEGER)')
conexao.commit()

while True:
    print('\n1 - Adicionar tarefa')
    print('2 - Listar tarefas')
    print('3 - Marcar como concluida')
    print('4 - Apagar tarefa')
    print('5 - Sair')

    opcao = input('Escolha uma opção: ')

    if opcao == '5':
        break

    elif opcao == '1':
        descricao = input('Digite a descrição da tarefa: ')
        cursor.execute('INSERT INTO tarefas (descricao, concluida) VALUES (?,?)', (descricao, 0))
        conexao.commit()
        print('Tarefa adicionada!')

    elif opcao == '2':
        cursor.execute('SELECT * FROM tarefas')
        tarefas = cursor.fetchall()
        for tarefa in tarefas:
            status = 'Concluida' if tarefa[2] == 1 else "Pendente"
            print(f'{tarefa[0]} - {tarefa[1]} - {status}')

    elif opcao == '3':
        id_tarefa = input('Digite o ID da tarefa a marcar como concluida: ')
        cursor.execute('UPDATE tarefas SET concluida = 1 WHERE id = ?', (id_tarefa,))
        conexao.commit()
        print('Tarefa marcada como concluida!')

    elif opcao == '4':
        id_tarefa = input('Digite o ID da tarefa a apagar: ')
        cursor.execute('DELETE FROM tarefas WHERE id = ?', (id_tarefa,))
        conexao.commit()
        print('Tarefa apagada!')
        print(f'linhas afetadas: {cursor.rowcount}')
