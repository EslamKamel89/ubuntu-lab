import os
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI

app = FastAPI()

DATA_DIR = Path("/app/data")
CONFIG_FILE = Path("/app/config/mode.txt")


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/identity")
def identity():
    return {
        "pid": os.getpid(),
        "uid": os.getuid(),
        "euid": os.geteuid(),
        "gid": os.getgid(),
        "egid": os.getegid(),
        "groups": os.getgroups(),
    }


@app.get("/config")
def config():
    return {"config": CONFIG_FILE.read_text().strip()}


@app.post("/reports")
def create_report():
    report_id = uuid4().hex
    report_path = DATA_DIR / f"{report_id}.txt"
    report_path.write_text("Order report generated\n")
    return {
        "id": report_id,
        "owner_uid": report_path.stat().st_uid,
        "owner_gid": report_path.stat().st_gid,
    }


@app.get("/reports")
def list_reports():
    return {"reports": [file.name for file in DATA_DIR.glob("*.txt")]}
