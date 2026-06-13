from fastapi import APIRouter, HTTPException
from utils.command_runner import execute_linux_command

router = APIRouter(prefix="/system", tags=["System Metrics"])

@router.get("/uptime")
async def get_uptime():
    try:
        output = execute_linux_command(["uptime"])
        return {"command": "uptime", "output": output}
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/disk")
async def get_disk_usage():
    try:
        output = execute_linux_command(["df", "-h"])
        return {"command": "df -h", "output": output}
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/memory")
async def get_memory_usage():
    try:
        output = execute_linux_command(["free", "-m"])
        return {"command": "free -m", "output": output}
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/user")
async def get_current_user():
    try:
        output = execute_linux_command(["whoami"])
        return {"command": "whoami", "output": output}
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))