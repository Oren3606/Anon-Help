"""
notes
qr has a code (id for school and sticker physical location)
another random code generated for user on server and sent on a non-secure channel

"""
from fastapi import APIRouter


router_server = APIRouter(prefix="/server", tags=["server"])

from .connection import * # todo

