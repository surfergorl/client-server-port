import socket
# TODO renamed served file, rather than HW. change contents. 


def run_client():


    server_port_response = (input("Press enter to use port 8000: "))
    if server_port_response == "":
        server_port = 8000

    server_ip_response = input("Press enter to use IP 0.0.0.0: ")
    if server_ip_response == "":
        server_ip = "0.0.0.0"

    request_file = input("Enter the file you are requesting from the server: ")
    get = "GET /" + request_file + " HTTP/1.1"
    
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((server_ip,server_port))

    try: 
        client_socket.send(get.encode())
        returned_message = client_socket.recv(1024).decode()
        print("Server response 1 ", returned_message)
    except Exception as e: 
            print("An error occured: ", e)



    client_socket.close()
    print("Client socket connection closed")

run_client()

