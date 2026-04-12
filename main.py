# entry point
import sys
from fastapi import FastAPI
from src import api
from src import exceptions

app = FastAPI()

role = sys.argv[1]
while True: # fixme lazy logic
    try:
        match role:
            case 0:
                exit()
            case 1:
                server
            case 2:
                if is_inisialized(server):
                    operator
                else:
                    raise Exception("Server not initialized")
            case 3:
                if is_initialized(operator):
                    user
                    else:
                    raise Exception("Operator not initialized")
            case _:
                raise exceptions.GeneralLogicException

    except exceptions.AnonHelpBaseException as e:
        print("No role selected:", e)
        role = input(f"choose role:\n\n0 - exit\n1 - server\n2 - operator\n3 - user")

#ez
