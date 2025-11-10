import socket
import threading
import queue


def operative():
    operation = ''
    while operation not in ('1', '2', '3'):
        print("Input: \n1 if You want to quit.\n2 if You want to send a message.\n3 if You want check unread messages.")
        operation = input('')
    return int(operation)

def sending():
    message = input('Input a message:\n')
    s.send(message.encode())
    print('The message has been sent successfully\n')

def recving_data(s, recv_data):
    while True:
        try:
            recv_data.put(s.recv(1024).decode())
        except OSError:
            break

def main():
    while True:
        operation = operative()
        if operation == 1:
            s.close()
            print('Bye')
            exit()
        if operation == 2:
            sending()
        if operation == 3:
            print_message(recv_data)

def print_message(q):
    with q.mutex:
        snapshot = list(q.queue)
        if snapshot:
            print('Messages:')
            for msg in snapshot:
                print('->', msg)
            print('')
        else:
            print("You haven't received any messages.\n")

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
port = 8888
s.connect(('', port))
recv_data = queue.Queue()
messages = []
t1 = threading.Thread(target=recving_data, args=(s, recv_data), daemon=True)

if __name__ == "__main__":
    t1.start()
    main()
