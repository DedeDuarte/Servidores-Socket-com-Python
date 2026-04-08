import socket
import threading

HOST = '0.0.0.0'
PORT = 10427 # TIA/RA: 10427938
BUFFER_SIZE = 1024

# Flag global de controle do servidor
server_running = threading.Event()
server_running.set()

def iniciar_servidor():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f'[SERVIDOR] Rodando na porta {PORT}')
    return server

def receber_comando(conn):
    try:
        data = conn.recv(BUFFER_SIZE)
        if not data:
            return None
        return data.decode()
    except:
        return None

def modo_chat(conn):
    print('\n[!] Iniciando chat:')
    while True:
        print('\r[CLIENTE]:  <...>', end='')
        msg = conn.recv(BUFFER_SIZE).decode()

        if msg == 'QUIT':
            break

        print('\r' + ' ' * 50, end='\r')
        print(f'[CLIENTE]:  {msg}')
        resposta = input('[SERVIDOR]: ')
        conn.send(resposta.encode())

    print('\r[!] Chat encerrado:\n')

def receber_arquivo(conn):
    nome_arquivo = conn.recv(BUFFER_SIZE).decode()
    tamanho = int(conn.recv(BUFFER_SIZE).decode())

    with open('recv_' + nome_arquivo, 'wb') as f:
        recebido = 0

        while recebido < tamanho:
            dados = conn.recv(BUFFER_SIZE)
            f.write(dados)
            recebido += len(dados)

    print(f'[+] Arquivo recebido: {nome_arquivo}')

def processar_cliente(conn, addr):
    print(f'[+] Conectado: {addr}')

    while True:
        cmd = receber_comando(conn)

        if not cmd:
            break

        if cmd == 'CHAT':
            modo_chat(conn)

        elif cmd == 'FILE':
            receber_arquivo(conn)

        elif cmd == 'EXIT':
            break

        elif cmd == 'TERMINATE':
            print('\n[!] Encerrando servidor...')
            server_running.clear()
            break

        else:
            print('[!] Comando desconhecido')

    conn.close()
    print(f'[-] Desconectado: {addr}')


def aceitar_conexoes(server):
    server.settimeout(1)  # evita travar no accept()

    while server_running.is_set():
        try:
            conn, addr = server.accept()
            thread = threading.Thread(
                target=processar_cliente,
                args=(conn, addr)
            )
            thread.start()

        except socket.timeout:
            continue

    server.close()
    print('[SERVIDOR] Encerrado.')


def main():
    server = iniciar_servidor()
    aceitar_conexoes(server)


if __name__ == '__main__':
    main()