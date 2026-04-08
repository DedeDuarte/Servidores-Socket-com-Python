import socket
import os

HOST = '127.0.0.1'
PORT = 10427 # TIA/RA: 10427938

def criar_conexao():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    return client

def menu():
    print('\n1 - Chat')
    print('2 - Enviar arquivo')
    print('3 - Sair')
    print('4 - Terminar servidor')
    return input('Escolha: ')

def modo_chat(client):
    print('\n[!] Iniciando chat:')
    while True:
        msg = input('[CLEINTE]:  ')
        client.send(msg.encode())

        if msg == 'QUIT':
            break

        print('\r[SERVIDOR]: <...>', end='')
        resposta = client.recv(1024).decode()

        print('\r' + ' ' * 50, end='\r')
        print(f'[SERVIDOR]: {resposta}')

    print('\n[!] Chat encerrado:')

def enviar_arquivo(client):
    caminho = input('Caminho do arquivo: ')

    if not os.path.exists(caminho):
        print('Arquivo não existe')
        return

    nome = os.path.basename(caminho)
    tamanho = os.path.getsize(caminho)

    client.send(nome.encode())
    client.send(str(tamanho).encode())

    with open(caminho, 'rb') as f:
        while True:
            dados = f.read(1024)
            if not dados:
                break
            client.send(dados)

    print('[+] Arquivo enviado!')

def loop_principal(client):
    while True:
        op = menu()

        if op == '1':
            client.send('CHAT'.encode())
            modo_chat(client)

        elif op == '2':
            client.send('FILE'.encode())
            enviar_arquivo(client)

        elif op == '3':
            client.send('EXIT'.encode())
            break

        elif op == '4':
            client.send('TERMINATE'.encode())
            break

        else:
            print('Opção inválida')

def main():
    client = criar_conexao()
    loop_principal(client)
    client.close()

if __name__ == '__main__':
    main()