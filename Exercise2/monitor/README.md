# Server Status Monitor

A small system that checks whether target servers are online.

## Members
- Sudkhet Wannapho 6714951012

## How to run
1. Edit the target servers in `config/servers.json`
2. Run:
   ```bash
   docker compose up --build
   ```
3. Open http://localhost:8080

## Results
### Online
![Server Online](docs/screenshots/dashboard-online.png)

### Offline (simulated failure)
![Server Offline](docs/screenshots/dashboard-offline.png)
