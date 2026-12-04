@'
# Chapter 4 - Network Software Design

## Members
- Sudkhet Wannapho 6714951012

## Exercise 1: Load Balancer (HAProxy + 2 Flask servers)
```bash
cd ex1-load-balancer
docker compose up --build
```
Open http://localhost:8080 and refresh: responses alternate between Server 1 and Server 2 (round robin).
### Server1
<img width="1919" height="1079" alt="server1" src="https://github.com/user-attachments/assets/35d1d74c-051f-40b9-9970-e93c2a451dbb" />


### Server2
<img width="1919" height="1079" alt="server2" src="https://github.com/user-attachments/assets/93930f28-cbf3-43ac-9507-0aa322f7fc5a" />


## Exercise 2: Server Monitoring System
```bash
cd ex2-server-monitor
docker compose up --build
```
Edit targets in `config/servers.json`, then open http://localhost:8080

### Online
<img width="1919" height="1027" alt="dashboard-online" src="https://github.com/user-attachments/assets/01f091ef-26c7-4aa6-ad95-b65c54430728" />

### Offline (simulated failure)
<img width="1919" height="1034" alt="dashboard-offline" src="https://github.com/user-attachments/assets/e59f99af-dae5-4c03-a155-e9b6bf6ddb1c" />
