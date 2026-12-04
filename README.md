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

![Server 1](ex1-load-balancer/docs/screenshots/server1.png)
![Server 2](ex1-load-balancer/docs/screenshots/server2.png)

## Exercise 2: Server Monitoring System
```bash
cd ex2-server-monitor
docker compose up --build
```
Edit targets in `config/servers.json`, then open http://localhost:8080

### Online
![Online](ex2-server-monitor/docs/screenshots/dashboard-online.png)

### Offline (simulated failure)
![Offline](ex2-server-monitor/docs/screenshots/dashboard-offline.png)
