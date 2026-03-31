# todo server should also manage operators via a DB
#   operator number, first name, list of timestamps in and out + availability, is_online boolean
#   system will naively choose operator with minimal hours over predetermined intervals of duty
#   other functions could include requesting more operators, reducing operators (only one "available, all offline)
from socket import * #socket, AF_INET, SOCK_STREAM, gethostname, gethostbyname
import threading
from fastapi import APIRouter
from common.config import server_config

router_standby = APIRouter(prefix="/connection", tags=["connection"])

router_standby.get("/wait")
def wait():
    HOST = server_config["host"]
    PORT = server_config["port"]
    HOST = '0.0.0.0'  # Listen on all available interfaces
    PORT = 8888  # Default port for incoming connections

    skt = socket(AF_INET, SOCK_STREAM)

    try:
        # Bind socket to host and port
        skt.bind((HOST, PORT))

        # Listen for incoming connections with a backlog of 5
        skt.listen(5)
        print(f"Server listening on {HOST}:{PORT}")

        # Main server loop - accept incoming connections
        while True:
            # Accept incoming connection
            client_socket, client_address = skt.accept()
            print(f"New connection from {client_address}")

            # from here, the packet forst needs to be identified to choose where to pass the connection-
            # operator, user, or undetected (fail)
            if _myf(client_socket, client_address) == 1: # operator- put in wait state for server to redirect users
                pass
            elif _myf(client_socket, client_address) == 2: # user- redirect to most available operator (online, least ongoing calls)
                pass
            else:
                client_socket.close()
                print("Connection type undetected")

    except OSError as e:
        print(f"Socket error: {e}")
    finally:
        skt.close()

#this is the function that will decide whether to pass the connection to the operator, user, or fail
def _myf(client_socket, client_address):# i need to find a name for this
    if ...:
        return 1
    elif ...:
        return 2
    else:
        return -1

# wow, messy
