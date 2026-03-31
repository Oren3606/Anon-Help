# entry point
import sys

from src.server import *
import src.server

from src import user
from src import operator
from src import server
from src import common
from fastapi import FastAPI

app = FastAPI()

role = sys.argv[1]

if role is None:
    role = input(f"choose role:\n\n1 - server\n2 - user\n3 - operator")

match role:
    case 1:
        server
    case 2:
        user
    case 3:
        operator
#ez
