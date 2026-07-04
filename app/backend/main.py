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