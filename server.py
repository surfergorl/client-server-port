import socket 

def run_server():

    file_path = '/HW.html'

    server_ip = "0.0.0.0"
    port = 8000
    backlog = 5
    bytes_to_receive = 1024
    
    # initialize welcome socket, with IPv4, TCP and default protocol
    server_welcome_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM,0)
    
    # binding socket to IP address and port
    server_welcome_socket.bind((server_ip, port))
    print(f"Listening on {server_ip}:{port}")
    server_welcome_socket.listen(backlog)

    # infinite loop to ensure server is continously listening 
    while (True):
        server_connection_socket, client_address = server_welcome_socket.accept()


        # decode to human readable string 
        request = server_connection_socket.recv(bytes_to_receive).decode()
        headers = request.split('\n') 
        first_header = headers[0].split()

        http_method = first_header[0]
        path = first_header[1]


        if http_method == 'GET':
            if path == file_path:
                input = open('HW.html')
                content = input.read()
                input.close()
                print("Response served : ", file_path)
                response = 'HTTP/1.1 200 OK \n\n' + content 

            else: 
                response = 'HTTP/1.1 404 Not Found\n\nFile Not Found'


        server_connection_socket.sendall(response.encode())

run_server() 




