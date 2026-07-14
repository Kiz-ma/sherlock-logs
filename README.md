# Sherlock Logs

This repository contains an educational environment for centralized logging, monitoring, and infrastructure automation. It uses Vagrant and Ansible to provision a multi-tier network consisting of web servers, an application server, a database, a CI/CD pipeline, and an observability stack (ELK and Prometheus/Grafana).

---

## Architecture Overview

The provisioning process creates 7 virtual machines.

| Hostname | IP Address | Primary Role | Key Software |
| --- | --- | --- | --- |
| lb01 | `192.168.56.10` | Load Balancer | HAProxy |
| web01 | `192.168.56.11` | Frontend Server | Nginx, Docker |
| web02 | `192.168.56.12` | Frontend Server | Nginx, Docker |
| app01 | `192.168.56.13` | Application Server | Node.js, Docker |
| db01 | `192.168.56.14` | Database Server | PostgreSQL, Redis |
| ci01 | `192.168.56.15` | CI/CD Server | Jenkins |
| mon01 | `192.168.56.16` | Observability Server | ELK Stack, Prometheus, Grafana |

---

## Setup Requirements (SETUP NOT REQUIRED FOR REVIEW, ONLY DO IF NECESSARY SINCE IT TAKES A WHILE TO SET UP)

- VirtualBox
- Vagrant
- Git

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/kenetjets/sherlock-logs.git
   cd sherlock-logs
   ```

2. Provision the environment:
   ```bash
   vagrant up
   ```
   *Note: Initial provisioning requires significant time to download base images and configure services via Ansible.*

---

## Usage Documentation

### Service Access
The following interfaces are accessible from the host machine:

- **Load Balancer:** http://192.168.56.10
- **Kibana:** http://192.168.56.16:5601
- **Grafana:** http://192.168.56.16:3000 (Credentials: admin / admin)
- **Prometheus:** http://192.168.56.16:9090

### Logging Infrastructure
Filebeat is deployed on all nodes to forward system and Docker logs to Logstash on `mon01`. Logstash processes these logs and indexes them in Elasticsearch.

To access the logs:
1. Open Kibana at http://192.168.56.16:5601.
2. Go to the Dashboards section to view the pre-configured System Logs, Docker Logs, and Application Logs.
3. Use the Discover section with the `filebeat-*` index pattern for manual log querying.

### Troubleshooting Scenarios
The environment supports testing and simulating infrastructure failures.

**Simulating a Service Failure:**
Stop the frontend container to observe metric and log changes.
```bash
vagrant ssh web01
sudo docker stop frontend
```

**Simulating Alert Triggers:**
Creating a container that continuously restarts will trigger the `ContainerHighRestarts` alert in Prometheus.

### Environment Management
To stop the virtual machines:
```bash
vagrant halt
```
To restart the virtual machines:
```bash
vagrant up
```
To destroy the virtual machines and remove all data:
```bash
vagrant destroy -f
```
