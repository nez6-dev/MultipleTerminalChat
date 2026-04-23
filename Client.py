import socket, sys, select

name = str(input('Identificador: ')).strip()

ip = str(input('IP do servidor: '))

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((ip, 5050))
s.send(name.encode('utf-8'))

while True:
    try:
        r, _, _ = select.select([s, sys.stdin], [], [])
        
        if s in r:
            print(s.recv(1024).decode('utf-8'))
        if sys.stdin in r:
            msg = sys.stdin.readline().rstrip()
            if msg != '/sair':
                s.send(str(msg.rstrip()).encode('utf-8'))
            else:
                s.send(msg.encode('utf-8'))
                s.close()
                print('[SERVER]: Você saiu da conversa.')
                break

    except KeyboardInterrupt:
        s.send('/sair'.encode('utf-8'))
        s.close()

        print('\n\033[1;31m[SERVER]: Você saiu da conversa.\033[0m]')
        break
        