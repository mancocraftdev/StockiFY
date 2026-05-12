# StockiFY Backup Server

Self-hosted backup server for the [StockiFY](https://play.google.com/store/apps/details?id=net.mancocraft.stockify) Android app.

## What it does

Stores encrypted ZIP backups of your StockiFY inventory. The Android app can upload, download, list, and delete backups through a simple REST API protected by an API key.

## Requirements

- Python 3.10+
- A Linux server (tested on Debian/Ubuntu, Proxmox LXC)
- Optional: Cloudflare Tunnel for HTTPS exposure without opening ports

## Quick install

```bash
# 1. Clone the repo
git clone https://github.com/mancocraft/stockify-server.git /opt/stockify-server
cd /opt/stockify-server

# 2. Install dependencies
pip3 install -r requirements.txt

# 3. Create backup directory
mkdir -p /var/stockify/backups

# 4. Generate a strong API key
python3 -c "import secrets; print(secrets.token_urlsafe(24))"

# 5. Edit the service file with your API key
nano stockify-server.service

# 6. Install and enable the systemd service
cp stockify-server.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable stockify-server
systemctl start stockify-server

# 7. Verify it works
curl http://localhost:8001/health
# Expected: {"status":"ok"}
```

## Exposing publicly with Cloudflare Tunnel

If you use Cloudflare Tunnel, add a public hostname pointing to `http://127.0.0.1:8001` with type `HTTP`.

> **Important:** the service must listen on `0.0.0.0`, not `127.0.0.1`, for Cloudflare Tunnel to reach it.

## API endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check (no auth) |
| POST | `/backup` | Upload a backup (multipart, field `file`) |
| GET | `/backups` | List all backups |
| GET | `/backup/{filename}` | Download a backup |
| DELETE | `/backup/{filename}` | Delete a backup |

All endpoints except `/health` require the header:
```
Authorization: Bearer your-api-key-here
```

## App configuration

In StockiFY → Settings → Cloud Backup → Custom Server:
- **URL**: `https://your-domain.com` (or `http://your-local-ip:8001` for LAN only)
- **API Key**: the key you generated in step 4

## Environment variables

| Variable | Default | Description |
|----------|---------|-------------|
| `STOCKIFY_API_KEY` | `your-api-key-here` | Bearer token for API authentication |
| `STOCKIFY_BACKUP_DIR` | `/var/stockify/backups` | Directory where backups are stored |
| `STOCKIFY_MAX_BACKUPS` | `10` | Maximum number of backups to keep |

## License

MIT License — see [LICENSE](LICENSE)
