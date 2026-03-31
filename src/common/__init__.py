from fastapi import APIRouter

router_common = APIRouter(prefix="/common", tags=["common"])

from .config import router_config
# ...

router_common.include_router(router_config)
# ...
