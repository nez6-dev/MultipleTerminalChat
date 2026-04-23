import socket, select

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(('', 5050))

s.listen(10)
cli = [s]
names = ['names']
g = '\033[1;32m'
b = '\033[1;34m'
r = '\033[1;31m'
d = '\033[0m'

while True:
    ready, _, _ = select.select(cli, [], [])

    if cli[0] in ready:
        conn, _ = s.accept()
        name = conn.recv(1024).decode('utf-8')
        cli.append(conn)
        names.append(name)
        print(f'Usuário {names[-1]} conectado')
        for client in cli:
            if client != s:
                client.send(f'{b}[SERVER]{d}: Usuário {g}{names[-1]}{d} conectado'.encode('utf-8'))
    
    for client in cli:
        if client in ready and client != s:
            data = client.recv(1024)
            msg = data.decode('utf-8')

            if msg == '/sair':
                for others in cli:
                    if others !=s:
                        others.send(f'{r}[SERVER]: O usuário {names[cli.index(client)]} se desconectou.{d}'.encode('utf-8'))
                print(f'O usuário {names[cli.index(client)]} se desconectou.')
                
                del names[cli.index(client)]
                cli.remove(client)
                break
            else:
                for others in cli:
                    if others != s and others != client:
                        others.send(f'{g}{names[cli.index(client)]}{d}: {msg}'.encode('utf-8'))