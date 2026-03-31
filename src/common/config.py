from fastapi import *
import tomllib

router_config = APIRouter(prefix="/config", tags=["config"])

config_prefix_path = ""

with open((config_prefix_path + "operator" + ".toml"), "rb") as f:
    operator_config = tomllib.load(f)

with open((config_prefix_path + "server" + ".toml"), "rb") as f:
    server_config = tomllib.load(f)

with open((config_prefix_path + "operator" + ".toml"), "rb") as f:
    user_config = tomllib.load(f)

@router_config.get("/{key}")
def read_operator(key:str) -> str:
    return operator_config[key]

@router_config.get("/{key}")
def read_server(key:str) -> str:
    return server_config[key]

@router_config.get("/{key}")
def read_user(key:str) -> str:
    return user_config[key]

@router_config.put("/{key}")
def modify_operator(key:str, value:str):
    pass

@router_config.put("/{key}")
def modify_server(key:str, value:str):
    pass

@router_config.put("/{key}")
def modify_user(key:str, value:str):
    pass

def _check_key(key:str, config_file:str):
    pass

def _check_value(value:str, config_file:str):
    pass
