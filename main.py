from fastapi import FastAPI, UploadFile, File, HTTPException, Security
from fastapi.responses import FileResponse
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pathlib import Path
from datetime import datetime
import shutil, os

app = FastAPI(title="StockiFY Backup API")
security = HTTPBearer()

# Change this to a strong random key before deploying
API_KEY = os.environ.get("STOCKIFY_API_KEY", "your-api-key-here")
BACKUP_DIR = Path(os.environ.get("STOCKIFY_BACKUP_DIR", "/var/stockify/backups"))
MAX_BACKUPS = int(os.environ.get("STOCKIFY_MAX_BACKUPS", "10"))


def auth(creds: HTTPAuthorizationCredentials = Security(security)):
    if creds.credentials != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return creds.credentials


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/backup")
async def upload_backup(file: UploadFile = File(...), key: str = Security(auth)):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"backup_{ts}_{file.filename}"
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    filepath = BACKUP_DIR / filename
    with filepath.open("wb") as f:
        shutil.copyfileobj(file.file, f)
    backups = sorted(BACKUP_DIR.iterdir(), key=os.path.getmtime)
    for old in backups[:-MAX_BACKUPS]:
        old.unlink()
    return {"filename": filename, "size": filepath.stat().st_size}


@app.get("/backups")
def list_backups(key: str = Security(auth)):
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    files = []
    for f in sorted(BACKUP_DIR.iterdir(), key=os.path.getmtime, reverse=True):
        if f.is_file():
            stat = f.stat()
            files.append({
                "name": f.name,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%d/%m/%Y %H:%M")
            })
    return files


@app.get("/backup/{filename}")
def download_backup(filename: str, key: str = Security(auth)):
    filepath = BACKUP_DIR / filename
    if not filepath.exists():
        raise HTTPException(status_code=404, detail="Backup not found")
    return FileResponse(str(filepath), filename=filename)


@app.delete("/backup/{filename}")
def delete_backup(filename: str, key: str = Security(auth)):
    filepath = BACKUP_DIR / filename
    if not filepath.exists():
        raise HTTPException(status_code=404, detail="Backup not found")
    filepath.unlink()
    return {"deleted": filename}
