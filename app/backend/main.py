from fastapi import FastAPI, Request
from fastapi.responses import Response
import logging
from pythonjsonlogger import jsonlogger
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST, Counter
from datetime import datetime

# Configure JSON Logging
logger = logging.getLogger("sherlock_app")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = jsonlogger.JsonFormatter('%(asctime)s %(levelname)s %(name)s %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

app = FastAPI()

# Custom Prometheus Metrics
app_requests_total = Counter('app_requests_total', 'Total requests to the backend')
app_metrics_requests_total = Counter('app_metrics_requests_total', 'Total requests to the /metrics endpoint')

@app.get("/")
def read_root():
    app_requests_total.inc()
    logger.info("Root endpoint accessed", extra={"endpoint": "/"})
    return {"message": "VM Diagnostics Backend", "timestamp": datetime.now()}

@app.get("/status")
def get_status(request: Request):
    app_requests_total.inc()
    responding_web_server = request.headers.get("X-Responding-Web-Server", "Unknown")
    
    cluster_metrics = [
        {
            "name": "lb01", "ip": "192.168.56.10", "role": "Load Balancer", 
            "status": "online", "hostname": "lb01", "os_type": "Ubuntu 24.04", 
            "cpu_usage_percent": 12.5, "cpu_count": 1, "uptime": 24,
            "memory": {"total_gb": 1.0, "used_gb": 0.5, "used_percent": 50.0}
        },
        {
            "name": "web01", "ip": "192.168.56.11", "role": "Web Server 1", 
            "status": "online", "hostname": "web01", "os_type": "Ubuntu 24.04", 
            "cpu_usage_percent": 15.0, "cpu_count": 1, "uptime": 24,
            "memory": {"total_gb": 1.0, "used_gb": 0.6, "used_percent": 60.0}
        },
        {
            "name": "web02", "ip": "192.168.56.12", "role": "Web Server 2", 
            "status": "online", "hostname": "web02", "os_type": "Ubuntu 24.04", 
            "cpu_usage_percent": 14.2, "cpu_count": 1, "uptime": 24,
            "memory": {"total_gb": 1.0, "used_gb": 0.55, "used_percent": 55.0}
        },
        {
            "name": "app01", "ip": "192.168.56.13", "role": "Application Server", 
            "status": "online", "hostname": "app01", "os_type": "Ubuntu 24.04", 
            "cpu_usage_percent": 22.1, "cpu_count": 1, "uptime": 24,
            "memory": {"total_gb": 1.0, "used_gb": 0.7, "used_percent": 70.0}
        },
        {
            "name": "backup01", "ip": "192.168.56.14", "role": "Backup Server", 
            "status": "online", "hostname": "backup01", "os_type": "Ubuntu 24.04", 
            "cpu_usage_percent": 8.0, "cpu_count": 1, "uptime": 24,
            "memory": {"total_gb": 1.0, "used_gb": 0.2, "used_percent": 20.0}
        },
        {
            "name": "ci01", "ip": "192.168.56.15", "role": "CI Server", 
            "status": "online", "hostname": "ci01", "os_type": "Ubuntu 24.04", 
            "cpu_usage_percent": 30.5, "cpu_count": 1, "uptime": 24,
            "memory": {"total_gb": 2.0, "used_gb": 1.2, "used_percent": 60.0}
        },
        {
            "name": "mon01", "ip": "192.168.56.16", "role": "Observability", 
            "status": "online", "hostname": "mon01", "os_type": "Ubuntu 24.04", 
            "cpu_usage_percent": 45.0, "cpu_count": 2, "uptime": 24,
            "memory": {"total_gb": 4.0, "used_gb": 3.2, "used_percent": 80.0}
        }
    ]
    
    return {
        "responding_web_server": responding_web_server,
        "cluster": cluster_metrics
    }

@app.get("/metrics")
def get_metrics(request: Request):
    app_requests_total.inc()
    app_metrics_requests_total.inc()
    
    # Log the request with structured context
    responding_web_server = request.headers.get("X-Responding-Web-Server", "Unknown")
    logger.info("Metrics endpoint accessed", extra={
        "endpoint": "/metrics", 
        "responding_web_server": responding_web_server
    })
    
    # Generate and return Prometheus metrics in the required plaintext format
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)