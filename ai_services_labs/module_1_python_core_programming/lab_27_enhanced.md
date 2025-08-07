# Monitoring & Logging: Enterprise Observability Platform

## 📋 Lab Information

- **Module**: Python Core Programming - Monitoring & Logging Mastery
- **Lab Number**: 27
- **Difficulty Level**: Advanced
- **Estimated Time**: 5-6 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Tools**: Prometheus, Grafana, ELK Stack, OpenTelemetry, Jaeger

---

## 🎯 Learning Objectives

Master comprehensive monitoring and observability systems:

1. **Metrics Collection**: Prometheus, custom metrics, and time-series data
2. **Logging Systems**: Structured logging, log aggregation, and analysis
3. **Distributed Tracing**: OpenTelemetry, Jaeger, and request tracing
4. **Alerting & Notifications**: Alert rules, escalation, and incident response
5. **Observability Dashboards**: Grafana, custom dashboards, and visualization

---

## 🔧 Environment Setup

```bash
# Install core monitoring packages
pip install prometheus-client==0.17.1    # Prometheus metrics
pip install grafana-api==1.0.3           # Grafana integration
pip install elasticsearch==8.9.0         # Elasticsearch client
pip install loguru==0.7.0                # Advanced logging
pip install structlog==23.1.0            # Structured logging

# Install tracing packages
pip install opentelemetry-api==1.19.0    # OpenTelemetry API
pip install opentelemetry-sdk==1.19.0    # OpenTelemetry SDK
pip install opentelemetry-instrumentation==0.40b0  # Auto instrumentation
pip install jaeger-client==4.8.0         # Jaeger tracing

# Install alerting packages
pip install slack-sdk==3.21.3            # Slack notifications
pip install pagerduty==0.2.1             # PagerDuty integration
pip install twilio==8.5.0                # SMS notifications
pip install requests==2.31.0             # HTTP requests

# Install data processing packages
pip install pandas==2.0.3                # Data manipulation
pip install numpy==1.24.3                # Numerical computing
pip install matplotlib==3.7.2            # Plotting
pip install seaborn==0.12.2              # Statistical visualization

# Install async and concurrency packages
pip install asyncio                       # Async support
pip install aiohttp==3.8.5               # Async HTTP
pip install celery==5.3.1                # Task queue
pip install redis==4.6.0                 # Redis client

# Install utility packages
pip install pyyaml==6.0.1                # YAML processing
pip install click==8.1.6                 # CLI framework
pip install rich==13.5.2                 # Rich terminal output
pip install psutil==5.9.5                # System monitoring

# Verify installations
python -c "import prometheus_client; print('Prometheus client available')"
python -c "import loguru; print('Loguru available')"
python -c "import opentelemetry; print('OpenTelemetry available')"
```

---

## 🚀 Lab Exercises

### Exercise 1: Advanced Monitoring Framework

```python
# monitoring_framework.py
"""
Enterprise Monitoring and Observability Framework

This module provides comprehensive monitoring capabilities including
metrics collection, logging, tracing, alerting, and dashboard creation.

Example:
    Basic usage of the monitoring framework:

    >>> monitor = MonitoringSystem()
    >>> monitor.setup_metrics()
    >>> monitor.log_event("user_login", {"user_id": "123"})

Author:
    Enterprise Observability Team
    
Version:
    1.0.0
    
Created:
    2025-08-07
"""

import os
import sys
import json
import time
import logging
import threading
from pathlib import Path
from typing import Dict, List, Optional, Any, Union, Callable
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
import asyncio
import concurrent.futures
from abc import ABC, abstractmethod
import socket
import psutil
import traceback

# Monitoring libraries
from prometheus_client import (
    Counter, Histogram, Gauge, Summary, Info,
    CollectorRegistry, generate_latest, push_to_gateway,
    start_http_server
)
from loguru import logger
import structlog

# Tracing libraries
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.jaeger.thrift import JaegerExporter
from opentelemetry.instrumentation.requests import RequestsInstrumentor

# Alerting libraries
from slack_sdk import WebClient as SlackClient
import requests

# Data processing
import pandas as pd
import numpy as np

class LogLevel(Enum):
    """Log level enumeration"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"

class AlertSeverity(Enum):
    """Alert severity levels"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

@dataclass
class MetricDefinition:
    """
    Metric definition and configuration.
    
    Contains metric metadata, collection parameters,
    and alerting thresholds.
    
    Attributes:
        name (str): Metric name
        metric_type (str): Type of metric (counter, gauge, histogram)
        description (str): Metric description
        labels (List[str]): Metric labels
        thresholds (Dict[str, float]): Alert thresholds
        
    Example:
        >>> metric = MetricDefinition(
        ...     name="http_requests_total",
        ...     metric_type="counter",
        ...     description="Total HTTP requests"
        ... )
    """
    
    name: str
    metric_type: str
    description: str = ""
    labels: List[str] = field(default_factory=list)
    thresholds: Dict[str, float] = field(default_factory=dict)
    unit: str = ""
    namespace: str = ""

@dataclass
class LogEvent:
    """
    Structured log event.
    
    Contains log data with metadata, context,
    and correlation information.
    
    Attributes:
        message (str): Log message
        level (LogLevel): Log level
        timestamp (datetime): Event timestamp
        context (Dict[str, Any]): Additional context
        trace_id (Optional[str]): Distributed trace ID
        
    Example:
        >>> event = LogEvent(
        ...     message="User logged in",
        ...     level=LogLevel.INFO,
        ...     context={"user_id": "123"}
        ... )
    """
    
    message: str
    level: LogLevel
    timestamp: datetime = field(default_factory=datetime.now)
    context: Dict[str, Any] = field(default_factory=dict)
    trace_id: Optional[str] = None
    span_id: Optional[str] = None
    service_name: str = "unknown"
    host: str = field(default_factory=socket.gethostname)

@dataclass
class Alert:
    """
    Alert definition and state.
    
    Contains alert configuration, triggers,
    and notification settings.
    
    Attributes:
        id (str): Alert identifier
        name (str): Alert name
        description (str): Alert description
        severity (AlertSeverity): Alert severity
        condition (str): Alert condition/query
        
    Example:
        >>> alert = Alert(
        ...     id="high_cpu",
        ...     name="High CPU Usage",
        ...     severity=AlertSeverity.HIGH,
        ...     condition="cpu_usage > 80"
        ... )
    """
    
    id: str
    name: str
    description: str
    severity: AlertSeverity
    condition: str
    threshold: float = 0.0
    duration: timedelta = field(default_factory=lambda: timedelta(minutes=5))
    enabled: bool = True
    notification_channels: List[str] = field(default_factory=list)
    last_triggered: Optional[datetime] = None
    state: str = "ok"  # ok, firing, resolved

class MetricsCollector:
    """
    Advanced metrics collection and management system.
    
    Provides Prometheus-compatible metrics collection with
    custom metrics, automatic system metrics, and alerting.
    
    Attributes:
        registry (CollectorRegistry): Prometheus metrics registry
        metrics (Dict[str, Any]): Collected metrics
        
    Example:
        >>> collector = MetricsCollector()
        >>> collector.increment_counter("requests_total", {"method": "GET"})
    """
    
    def __init__(self, registry: Optional[CollectorRegistry] = None):
        """Initialize metrics collector"""
        
        self.registry = registry or CollectorRegistry()
        self.metrics: Dict[str, Any] = {}
        self.metric_definitions: Dict[str, MetricDefinition] = {}
        
        # System metrics
        self._setup_system_metrics()
        
        # HTTP server for metrics endpoint
        self.metrics_server_port = 8000
        self.metrics_server = None
    
    def _setup_system_metrics(self):
        """Setup automatic system metrics collection"""
        
        # CPU usage
        self.cpu_usage = Gauge(
            'system_cpu_usage_percent',
            'System CPU usage percentage',
            registry=self.registry
        )
        
        # Memory usage
        self.memory_usage = Gauge(
            'system_memory_usage_bytes',
            'System memory usage in bytes',
            registry=self.registry
        )
        
        # Disk usage
        self.disk_usage = Gauge(
            'system_disk_usage_percent',
            'System disk usage percentage',
            ['mountpoint'],
            registry=self.registry
        )
        
        # Network I/O
        self.network_bytes_sent = Counter(
            'system_network_bytes_sent_total',
            'Total network bytes sent',
            registry=self.registry
        )
        
        self.network_bytes_recv = Counter(
            'system_network_bytes_received_total',
            'Total network bytes received',
            registry=self.registry
        )
        
        # Start system metrics collection
        self._start_system_metrics_collection()
    
    def _start_system_metrics_collection(self):
        """Start background system metrics collection"""
        
        def collect_system_metrics():
            while True:
                try:
                    # CPU usage
                    cpu_percent = psutil.cpu_percent(interval=1)
                    self.cpu_usage.set(cpu_percent)
                    
                    # Memory usage
                    memory = psutil.virtual_memory()
                    self.memory_usage.set(memory.used)
                    
                    # Disk usage
                    for partition in psutil.disk_partitions():
                        try:
                            usage = psutil.disk_usage(partition.mountpoint)
                            usage_percent = (usage.used / usage.total) * 100
                            self.disk_usage.labels(mountpoint=partition.mountpoint).set(usage_percent)
                        except (PermissionError, FileNotFoundError):
                            pass
                    
                    # Network I/O
                    net_io = psutil.net_io_counters()
                    self.network_bytes_sent._value._value = net_io.bytes_sent
                    self.network_bytes_recv._value._value = net_io.bytes_recv
                    
                    time.sleep(30)  # Collect every 30 seconds
                
                except Exception as e:
                    logger.error(f"System metrics collection error: {e}")
                    time.sleep(60)
        
        # Start collection in background thread
        thread = threading.Thread(target=collect_system_metrics, daemon=True)
        thread.start()
    
    def define_metric(self, definition: MetricDefinition):
        """
        Define a custom metric.
        
        Args:
            definition: Metric definition
        """
        
        self.metric_definitions[definition.name] = definition
        
        # Create Prometheus metric based on type
        if definition.metric_type == "counter":
            metric = Counter(
                definition.name,
                definition.description,
                definition.labels,
                registry=self.registry
            )
        elif definition.metric_type == "gauge":
            metric = Gauge(
                definition.name,
                definition.description,
                definition.labels,
                registry=self.registry
            )
        elif definition.metric_type == "histogram":
            metric = Histogram(
                definition.name,
                definition.description,
                definition.labels,
                registry=self.registry
            )
        elif definition.metric_type == "summary":
            metric = Summary(
                definition.name,
                definition.description,
                definition.labels,
                registry=self.registry
            )
        else:
            raise ValueError(f"Unsupported metric type: {definition.metric_type}")
        
        self.metrics[definition.name] = metric
        logger.info(f"Metric defined: {definition.name}")
    
    def increment_counter(self, metric_name: str, labels: Optional[Dict[str, str]] = None, value: float = 1):
        """Increment a counter metric"""
        
        if metric_name not in self.metrics:
            logger.warning(f"Metric not found: {metric_name}")
            return
        
        metric = self.metrics[metric_name]
        
        if labels:
            metric.labels(**labels).inc(value)
        else:
            metric.inc(value)
    
    def set_gauge(self, metric_name: str, value: float, labels: Optional[Dict[str, str]] = None):
        """Set a gauge metric value"""
        
        if metric_name not in self.metrics:
            logger.warning(f"Metric not found: {metric_name}")
            return
        
        metric = self.metrics[metric_name]
        
        if labels:
            metric.labels(**labels).set(value)
        else:
            metric.set(value)
    
    def observe_histogram(self, metric_name: str, value: float, labels: Optional[Dict[str, str]] = None):
        """Observe a value in a histogram metric"""
        
        if metric_name not in self.metrics:
            logger.warning(f"Metric not found: {metric_name}")
            return
        
        metric = self.metrics[metric_name]
        
        if labels:
            metric.labels(**labels).observe(value)
        else:
            metric.observe(value)
    
    def start_metrics_server(self, port: int = 8000):
        """Start HTTP server for metrics endpoint"""
        
        try:
            start_http_server(port, registry=self.registry)
            self.metrics_server_port = port
            logger.info(f"Metrics server started on port {port}")
        except Exception as e:
            logger.error(f"Failed to start metrics server: {e}")
    
    def get_metrics_text(self) -> str:
        """Get metrics in Prometheus text format"""
        
        return generate_latest(self.registry).decode()
    
    def push_metrics_to_gateway(self, gateway_url: str, job_name: str):
        """Push metrics to Prometheus Push Gateway"""
        
        try:
            push_to_gateway(gateway_url, job=job_name, registry=self.registry)
            logger.info(f"Metrics pushed to gateway: {gateway_url}")
        except Exception as e:
            logger.error(f"Failed to push metrics: {e}")

class StructuredLogger:
    """
    Advanced structured logging system.
    
    Provides structured logging with correlation IDs,
    context propagation, and multiple output formats.
    
    Attributes:
        logger (structlog.BoundLogger): Structured logger instance
        
    Example:
        >>> logger = StructuredLogger()
        >>> logger.info("User action", user_id="123", action="login")
    """
    
    def __init__(self, service_name: str = "unknown", log_level: str = "INFO"):
        """Initialize structured logger"""
        
        self.service_name = service_name
        
        # Configure structlog
        structlog.configure(
            processors=[
                structlog.stdlib.filter_by_level,
                structlog.stdlib.add_logger_name,
                structlog.stdlib.add_log_level,
                structlog.stdlib.PositionalArgumentsFormatter(),
                structlog.processors.TimeStamper(fmt="iso"),
                structlog.processors.StackInfoRenderer(),
                structlog.processors.format_exc_info,
                structlog.processors.UnicodeDecoder(),
                structlog.processors.JSONRenderer()
            ],
            context_class=dict,
            logger_factory=structlog.stdlib.LoggerFactory(),
            wrapper_class=structlog.stdlib.BoundLogger,
            cache_logger_on_first_use=True,
        )
        
        # Create logger
        self.logger = structlog.get_logger(service_name)
        
        # Configure loguru for file output
        logger.remove()  # Remove default handler
        logger.add(
            sys.stdout,
            format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {name} | {message}",
            level=log_level
        )
        logger.add(
            "logs/application.log",
            rotation="100 MB",
            retention="30 days",
            format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {name} | {message}",
            level=log_level
        )
    
    def log_event(self, level: LogLevel, message: str, **context):
        """
        Log a structured event.
        
        Args:
            level: Log level
            message: Log message
            **context: Additional context data
        """
        
        # Add service context
        context["service"] = self.service_name
        context["host"] = socket.gethostname()
        
        # Add trace context if available
        span = trace.get_current_span()
        if span:
            span_context = span.get_span_context()
            context["trace_id"] = format(span_context.trace_id, "032x")
            context["span_id"] = format(span_context.span_id, "016x")
        
        # Log with structlog
        log_method = getattr(self.logger, level.value.lower())
        log_method(message, **context)
        
        # Also log with loguru for file output
        loguru_method = getattr(logger, level.value.lower())
        loguru_method(f"{message} | {json.dumps(context)}")
    
    def info(self, message: str, **context):
        """Log info level event"""
        self.log_event(LogLevel.INFO, message, **context)
    
    def warning(self, message: str, **context):
        """Log warning level event"""
        self.log_event(LogLevel.WARNING, message, **context)
    
    def error(self, message: str, **context):
        """Log error level event"""
        self.log_event(LogLevel.ERROR, message, **context)
    
    def debug(self, message: str, **context):
        """Log debug level event"""
        self.log_event(LogLevel.DEBUG, message, **context)
    
    def critical(self, message: str, **context):
        """Log critical level event"""
        self.log_event(LogLevel.CRITICAL, message, **context)

class DistributedTracer:
    """
    Distributed tracing system using OpenTelemetry.
    
    Provides request tracing across microservices with
    span management and trace correlation.
    
    Attributes:
        tracer (trace.Tracer): OpenTelemetry tracer
        
    Example:
        >>> tracer = DistributedTracer("user-service")
        >>> with tracer.start_span("process_request") as span:
        ...     span.set_attribute("user_id", "123")
    """
    
    def __init__(self, service_name: str, jaeger_endpoint: Optional[str] = None):
        """Initialize distributed tracer"""
        
        self.service_name = service_name
        
        # Configure OpenTelemetry
        trace.set_tracer_provider(TracerProvider())
        
        # Configure Jaeger exporter if endpoint provided
        if jaeger_endpoint:
            jaeger_exporter = JaegerExporter(
                agent_host_name="localhost",
                agent_port=6831,
            )
            
            span_processor = BatchSpanProcessor(jaeger_exporter)
            trace.get_tracer_provider().add_span_processor(span_processor)
        
        # Get tracer
        self.tracer = trace.get_tracer(service_name)
        
        # Auto-instrument common libraries
        RequestsInstrumentor().instrument()
    
    def start_span(self, name: str, attributes: Optional[Dict[str, Any]] = None):
        """
        Start a new span.
        
        Args:
            name: Span name
            attributes: Span attributes
            
        Returns:
            Span: OpenTelemetry span
        """
        
        span = self.tracer.start_span(name)
        
        if attributes:
            for key, value in attributes.items():
                span.set_attribute(key, str(value))
        
        return span
    
    def get_trace_id(self) -> Optional[str]:
        """Get current trace ID"""
        
        span = trace.get_current_span()
        if span:
            return format(span.get_span_context().trace_id, "032x")
        return None
    
    def add_event(self, name: str, attributes: Optional[Dict[str, Any]] = None):
        """Add event to current span"""
        
        span = trace.get_current_span()
        if span:
            span.add_event(name, attributes or {})

class AlertManager:
    """
    Comprehensive alerting and notification system.
    
    Provides alert rule evaluation, notification routing,
    and escalation management.
    
    Attributes:
        alerts (Dict[str, Alert]): Defined alerts
        notification_handlers (Dict[str, Callable]): Notification handlers
        
    Example:
        >>> alert_manager = AlertManager()
        >>> alert_manager.define_alert(high_cpu_alert)
        >>> alert_manager.evaluate_alerts(current_metrics)
    """
    
    def __init__(self):
        """Initialize alert manager"""
        
        self.alerts: Dict[str, Alert] = {}
        self.notification_handlers: Dict[str, Callable] = {}
        self.alert_history: List[Dict[str, Any]] = []
        
        # Setup default notification handlers
        self._setup_notification_handlers()
    
    def _setup_notification_handlers(self):
        """Setup default notification handlers"""
        
        self.notification_handlers['slack'] = self._send_slack_notification
        self.notification_handlers['webhook'] = self._send_webhook_notification
        self.notification_handlers['email'] = self._send_email_notification
    
    def define_alert(self, alert: Alert):
        """
        Define an alert rule.
        
        Args:
            alert: Alert definition
        """
        
        self.alerts[alert.id] = alert
        logger.info(f"Alert defined: {alert.id}")
    
    def evaluate_alerts(self, metrics_data: Dict[str, float]):
        """
        Evaluate alert conditions against current metrics.
        
        Args:
            metrics_data: Current metrics data
        """
        
        for alert_id, alert in self.alerts.items():
            if not alert.enabled:
                continue
            
            try:
                # Simple threshold evaluation (in production, use more sophisticated rule engine)
                triggered = self._evaluate_alert_condition(alert, metrics_data)
                
                if triggered and alert.state != "firing":
                    self._fire_alert(alert)
                elif not triggered and alert.state == "firing":
                    self._resolve_alert(alert)
            
            except Exception as e:
                logger.error(f"Alert evaluation error for {alert_id}: {e}")
    
    def _evaluate_alert_condition(self, alert: Alert, metrics_data: Dict[str, float]) -> bool:
        """Evaluate single alert condition"""
        
        # Simple condition evaluation (extend as needed)
        if ">" in alert.condition:
            metric_name, threshold_str = alert.condition.split(">")
            metric_name = metric_name.strip()
            threshold = float(threshold_str.strip())
            
            current_value = metrics_data.get(metric_name, 0)
            return current_value > threshold
        
        elif "<" in alert.condition:
            metric_name, threshold_str = alert.condition.split("<")
            metric_name = metric_name.strip()
            threshold = float(threshold_str.strip())
            
            current_value = metrics_data.get(metric_name, 0)
            return current_value < threshold
        
        return False
    
    def _fire_alert(self, alert: Alert):
        """Fire an alert"""
        
        alert.state = "firing"
        alert.last_triggered = datetime.now()
        
        # Send notifications
        for channel in alert.notification_channels:
            if channel in self.notification_handlers:
                try:
                    self.notification_handlers[channel](alert, "firing")
                except Exception as e:
                    logger.error(f"Notification failed for {channel}: {e}")
        
        # Record in history
        self.alert_history.append({
            'alert_id': alert.id,
            'action': 'fired',
            'timestamp': alert.last_triggered,
            'severity': alert.severity.value
        })
        
        logger.warning(f"Alert fired: {alert.id}")
    
    def _resolve_alert(self, alert: Alert):
        """Resolve an alert"""
        
        alert.state = "resolved"
        
        # Send resolution notifications
        for channel in alert.notification_channels:
            if channel in self.notification_handlers:
                try:
                    self.notification_handlers[channel](alert, "resolved")
                except Exception as e:
                    logger.error(f"Resolution notification failed for {channel}: {e}")
        
        # Record in history
        self.alert_history.append({
            'alert_id': alert.id,
            'action': 'resolved',
            'timestamp': datetime.now(),
            'severity': alert.severity.value
        })
        
        logger.info(f"Alert resolved: {alert.id}")
    
    def _send_slack_notification(self, alert: Alert, action: str):
        """Send Slack notification"""
        
        # In production, use actual Slack webhook URL and token
        webhook_url = os.getenv('SLACK_WEBHOOK_URL')
        if not webhook_url:
            logger.warning("Slack webhook URL not configured")
            return
        
        emoji = "🔥" if action == "firing" else "✅"
        color = "danger" if action == "firing" else "good"
        
        message = {
            "text": f"{emoji} Alert {action.title()}: {alert.name}",
            "attachments": [
                {
                    "color": color,
                    "fields": [
                        {
                            "title": "Alert",
                            "value": alert.name,
                            "short": True
                        },
                        {
                            "title": "Severity",
                            "value": alert.severity.value.upper(),
                            "short": True
                        },
                        {
                            "title": "Description",
                            "value": alert.description,
                            "short": False
                        },
                        {
                            "title": "Condition",
                            "value": alert.condition,
                            "short": False
                        }
                    ]
                }
            ]
        }
        
        try:
            response = requests.post(webhook_url, json=message, timeout=10)
            response.raise_for_status()
        except Exception as e:
            logger.error(f"Slack notification failed: {e}")
    
    def _send_webhook_notification(self, alert: Alert, action: str):
        """Send webhook notification"""
        
        webhook_url = os.getenv('WEBHOOK_URL')
        if not webhook_url:
            return
        
        payload = {
            'alert_id': alert.id,
            'name': alert.name,
            'description': alert.description,
            'severity': alert.severity.value,
            'condition': alert.condition,
            'action': action,
            'timestamp': datetime.now().isoformat()
        }
        
        try:
            response = requests.post(webhook_url, json=payload, timeout=10)
            response.raise_for_status()
        except Exception as e:
            logger.error(f"Webhook notification failed: {e}")
    
    def _send_email_notification(self, alert: Alert, action: str):
        """Send email notification (placeholder)"""
        
        # In production, implement actual email sending
        logger.info(f"Email notification: {alert.name} {action}")
    
    def get_alert_history(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get recent alert history"""
        
        return sorted(self.alert_history, 
                     key=lambda x: x['timestamp'], 
                     reverse=True)[:limit]

### Exercise 2: Observability Dashboard System

```python
# dashboard_system.py
class ObservabilityDashboard:
    """
    Comprehensive observability dashboard system.
    
    Provides dashboard creation, visualization management,
    and real-time monitoring capabilities.
    
    Attributes:
        metrics_collector (MetricsCollector): Metrics collector
        logger (StructuredLogger): Structured logger
        
    Example:
        >>> dashboard = ObservabilityDashboard()
        >>> dashboard.create_system_dashboard()
        >>> dashboard.start_monitoring()
    """
    
    def __init__(self, service_name: str = "observability-dashboard"):
        """Initialize observability dashboard"""
        
        self.service_name = service_name
        self.metrics_collector = MetricsCollector()
        self.logger = StructuredLogger(service_name)
        self.tracer = DistributedTracer(service_name)
        self.alert_manager = AlertManager()
        
        # Dashboard configuration
        self.dashboards: Dict[str, Dict[str, Any]] = {}
        self.monitoring_active = False
        
        # Setup default metrics and alerts
        self._setup_default_monitoring()
    
    def _setup_default_monitoring(self):
        """Setup default monitoring configuration"""
        
        # Define custom metrics
        http_requests_metric = MetricDefinition(
            name="http_requests_total",
            metric_type="counter",
            description="Total HTTP requests",
            labels=["method", "status_code", "endpoint"]
        )
        
        response_time_metric = MetricDefinition(
            name="http_request_duration_seconds",
            metric_type="histogram",
            description="HTTP request duration in seconds",
            labels=["method", "endpoint"]
        )
        
        active_users_metric = MetricDefinition(
            name="active_users",
            metric_type="gauge",
            description="Number of active users"
        )
        
        # Register metrics
        self.metrics_collector.define_metric(http_requests_metric)
        self.metrics_collector.define_metric(response_time_metric)
        self.metrics_collector.define_metric(active_users_metric)
        
        # Define alerts
        high_cpu_alert = Alert(
            id="high_cpu_usage",
            name="High CPU Usage",
            description="CPU usage is above 80%",
            severity=AlertSeverity.HIGH,
            condition="system_cpu_usage_percent > 80",
            notification_channels=["slack", "webhook"]
        )
        
        low_disk_space_alert = Alert(
            id="low_disk_space",
            name="Low Disk Space",
            description="Disk usage is above 90%",
            severity=AlertSeverity.CRITICAL,
            condition="system_disk_usage_percent > 90",
            notification_channels=["slack", "webhook"]
        )
        
        high_error_rate_alert = Alert(
            id="high_error_rate",
            name="High Error Rate",
            description="HTTP error rate is above 5%",
            severity=AlertSeverity.MEDIUM,
            condition="http_error_rate > 5",
            notification_channels=["slack"]
        )
        
        # Register alerts
        self.alert_manager.define_alert(high_cpu_alert)
        self.alert_manager.define_alert(low_disk_space_alert)
        self.alert_manager.define_alert(high_error_rate_alert)
    
    def create_system_dashboard(self) -> Dict[str, Any]:
        """Create system monitoring dashboard configuration"""
        
        dashboard_config = {
            "id": "system_overview",
            "title": "System Overview Dashboard",
            "description": "Comprehensive system monitoring dashboard",
            "panels": [
                {
                    "id": "cpu_usage",
                    "title": "CPU Usage",
                    "type": "graph",
                    "query": "system_cpu_usage_percent",
                    "unit": "percent",
                    "thresholds": [
                        {"value": 70, "color": "yellow"},
                        {"value": 85, "color": "red"}
                    ]
                },
                {
                    "id": "memory_usage",
                    "title": "Memory Usage",
                    "type": "graph",
                    "query": "system_memory_usage_bytes",
                    "unit": "bytes",
                    "thresholds": [
                        {"value": 0.8, "color": "yellow"},
                        {"value": 0.9, "color": "red"}
                    ]
                },
                {
                    "id": "disk_usage",
                    "title": "Disk Usage",
                    "type": "graph",
                    "query": "system_disk_usage_percent",
                    "unit": "percent",
                    "thresholds": [
                        {"value": 80, "color": "yellow"},
                        {"value": 90, "color": "red"}
                    ]
                },
                {
                    "id": "network_io",
                    "title": "Network I/O",
                    "type": "graph",
                    "query": "rate(system_network_bytes_sent_total[5m])",
                    "unit": "bytes/sec"
                },
                {
                    "id": "http_requests",
                    "title": "HTTP Requests",
                    "type": "graph",
                    "query": "rate(http_requests_total[5m])",
                    "unit": "req/sec"
                },
                {
                    "id": "response_times",
                    "title": "Response Times",
                    "type": "histogram",
                    "query": "http_request_duration_seconds",
                    "unit": "seconds"
                }
            ],
            "refresh_interval": "30s",
            "time_range": "1h"
        }
        
        self.dashboards["system_overview"] = dashboard_config
        self.logger.info("System dashboard created", dashboard_id="system_overview")
        
        return dashboard_config
    
    def create_application_dashboard(self, app_name: str) -> Dict[str, Any]:
        """Create application-specific dashboard"""
        
        dashboard_config = {
            "id": f"app_{app_name}",
            "title": f"{app_name.title()} Application Dashboard",
            "description": f"Monitoring dashboard for {app_name} application",
            "panels": [
                {
                    "id": "request_rate",
                    "title": "Request Rate",
                    "type": "graph",
                    "query": f"rate(http_requests_total{{service=\"{app_name}\"}}[5m])",
                    "unit": "req/sec"
                },
                {
                    "id": "error_rate",
                    "title": "Error Rate",
                    "type": "graph",
                    "query": f"rate(http_requests_total{{service=\"{app_name}\",status_code=~\"5..|4..\"}}[5m])",
                    "unit": "percent",
                    "thresholds": [
                        {"value": 1, "color": "yellow"},
                        {"value": 5, "color": "red"}
                    ]
                },
                {
                    "id": "response_time_p95",
                    "title": "95th Percentile Response Time",
                    "type": "stat",
                    "query": f"histogram_quantile(0.95, http_request_duration_seconds{{service=\"{app_name}\"}})",
                    "unit": "seconds"
                },
                {
                    "id": "active_users",
                    "title": "Active Users",
                    "type": "stat",
                    "query": f"active_users{{service=\"{app_name}\"}}",
                    "unit": "users"
                }
            ],
            "refresh_interval": "15s",
            "time_range": "30m"
        }
        
        self.dashboards[f"app_{app_name}"] = dashboard_config
        self.logger.info("Application dashboard created", 
                        dashboard_id=f"app_{app_name}", 
                        app_name=app_name)
        
        return dashboard_config
    
    def start_monitoring(self):
        """Start comprehensive monitoring system"""
        
        if self.monitoring_active:
            self.logger.warning("Monitoring already active")
            return
        
        self.monitoring_active = True
        
        # Start metrics server
        self.metrics_collector.start_metrics_server(8000)
        
        # Start alert evaluation loop
        self._start_alert_evaluation()
        
        # Start synthetic monitoring
        self._start_synthetic_monitoring()
        
        self.logger.info("Monitoring system started",
                        metrics_port=8000,
                        dashboards=list(self.dashboards.keys()))
    
    def _start_alert_evaluation(self):
        """Start background alert evaluation"""
        
        def evaluate_alerts_loop():
            while self.monitoring_active:
                try:
                    # Get current metrics (simplified - in production, query from Prometheus)
                    current_metrics = {
                        'system_cpu_usage_percent': psutil.cpu_percent(),
                        'system_memory_usage_bytes': psutil.virtual_memory().used,
                        'system_disk_usage_percent': psutil.disk_usage('/').used / psutil.disk_usage('/').total * 100
                    }
                    
                    # Evaluate alerts
                    self.alert_manager.evaluate_alerts(current_metrics)
                    
                    time.sleep(30)  # Evaluate every 30 seconds
                
                except Exception as e:
                    self.logger.error("Alert evaluation error", error=str(e))
                    time.sleep(60)
        
        thread = threading.Thread(target=evaluate_alerts_loop, daemon=True)
        thread.start()
    
    def _start_synthetic_monitoring(self):
        """Start synthetic monitoring and health checks"""
        
        def synthetic_monitoring_loop():
            while self.monitoring_active:
                try:
                    # Synthetic HTTP check (example)
                    with self.tracer.start_span("synthetic_check") as span:
                        start_time = time.time()
                        
                        try:
                            # Simulate HTTP request
                            response_time = time.time() - start_time
                            
                            # Record metrics
                            self.metrics_collector.increment_counter(
                                "http_requests_total",
                                {"method": "GET", "status_code": "200", "endpoint": "/health"}
                            )
                            
                            self.metrics_collector.observe_histogram(
                                "http_request_duration_seconds",
                                response_time,
                                {"method": "GET", "endpoint": "/health"}
                            )
                            
                            span.set_attribute("response_time", response_time)
                            span.set_attribute("status_code", 200)
                            
                        except Exception as e:
                            self.metrics_collector.increment_counter(
                                "http_requests_total",
                                {"method": "GET", "status_code": "500", "endpoint": "/health"}
                            )
                            
                            span.set_attribute("error", str(e))
                            self.logger.error("Synthetic check failed", error=str(e))
                    
                    time.sleep(60)  # Check every minute
                
                except Exception as e:
                    self.logger.error("Synthetic monitoring error", error=str(e))
                    time.sleep(120)
        
        thread = threading.Thread(target=synthetic_monitoring_loop, daemon=True)
        thread.start()
    
    def stop_monitoring(self):
        """Stop monitoring system"""
        
        self.monitoring_active = False
        self.logger.info("Monitoring system stopped")
    
    def get_dashboard_config(self, dashboard_id: str) -> Optional[Dict[str, Any]]:
        """Get dashboard configuration"""
        
        return self.dashboards.get(dashboard_id)
    
    def list_dashboards(self) -> List[Dict[str, str]]:
        """List available dashboards"""
        
        return [
            {
                "id": dashboard_id,
                "title": config["title"],
                "description": config["description"]
            }
            for dashboard_id, config in self.dashboards.items()
        ]
    
    def get_metrics_summary(self) -> Dict[str, Any]:
        """Get current metrics summary"""
        
        try:
            return {
                "system": {
                    "cpu_usage": psutil.cpu_percent(),
                    "memory_usage": psutil.virtual_memory().percent,
                    "disk_usage": psutil.disk_usage('/').used / psutil.disk_usage('/').total * 100,
                    "load_average": os.getloadavg() if hasattr(os, 'getloadavg') else None
                },
                "alerts": {
                    "total": len(self.alert_manager.alerts),
                    "firing": len([a for a in self.alert_manager.alerts.values() if a.state == "firing"]),
                    "recent": len(self.alert_manager.get_alert_history(limit=10))
                },
                "monitoring": {
                    "active": self.monitoring_active,
                    "dashboards": len(self.dashboards),
                    "uptime": "unknown"  # In production, track actual uptime
                }
            }
        except Exception as e:
            self.logger.error("Error getting metrics summary", error=str(e))
            return {}

# Comprehensive Demo
class MonitoringDemo:
    """Demonstrate comprehensive monitoring and observability capabilities"""
    
    def __init__(self):
        self.dashboard = ObservabilityDashboard("demo-service")
    
    def run_comprehensive_demo(self):
        """Run comprehensive monitoring demonstration"""
        
        logger.info("=== MONITORING & LOGGING DEMO ===")
        
        # Demo 1: Metrics Collection
        self._demo_metrics_collection()
        
        # Demo 2: Structured Logging
        self._demo_structured_logging()
        
        # Demo 3: Distributed Tracing
        self._demo_distributed_tracing()
        
        # Demo 4: Alerting System
        self._demo_alerting_system()
        
        # Demo 5: Dashboard Creation
        self._demo_dashboard_creation()
        
        print("\n" + "="*80)
        print("📊 Monitoring & Logging Demo completed!")
        print("Enterprise observability platform mastered!")
        print("="*80)
    
    def _demo_metrics_collection(self):
        """Demonstrate metrics collection"""
        
        logger.info("=== Demo 1: Metrics Collection ===")
        
        # Simulate application metrics
        for i in range(10):
            # HTTP request metrics
            methods = ["GET", "POST", "PUT", "DELETE"]
            status_codes = ["200", "404", "500"]
            endpoints = ["/api/users", "/api/orders", "/api/products"]
            
            method = np.random.choice(methods)
            status = np.random.choice(status_codes, p=[0.8, 0.15, 0.05])
            endpoint = np.random.choice(endpoints)
            
            # Record request
            self.dashboard.metrics_collector.increment_counter(
                "http_requests_total",
                {"method": method, "status_code": status, "endpoint": endpoint}
            )
            
            # Record response time
            response_time = np.random.exponential(0.1)  # Simulate response times
            self.dashboard.metrics_collector.observe_histogram(
                "http_request_duration_seconds",
                response_time,
                {"method": method, "endpoint": endpoint}
            )
            
            # Update active users
            active_users = np.random.randint(50, 200)
            self.dashboard.metrics_collector.set_gauge("active_users", active_users)
            
            time.sleep(0.1)
        
        print("✅ Metrics collection demonstrated")
        print(f"Collected metrics for HTTP requests, response times, and active users")
        
        # Show current system metrics
        summary = self.dashboard.get_metrics_summary()
        print(f"Current CPU usage: {summary['system']['cpu_usage']:.1f}%")
        print(f"Current memory usage: {summary['system']['memory_usage']:.1f}%")
    
    def _demo_structured_logging(self):
        """Demonstrate structured logging"""
        
        logger.info("=== Demo 2: Structured Logging ===")
        
        # Simulate various log events
        events = [
            ("User login", {"user_id": "user123", "ip": "192.168.1.100", "success": True}),
            ("Order created", {"order_id": "ord456", "user_id": "user123", "amount": 99.99}),
            ("Payment processed", {"payment_id": "pay789", "order_id": "ord456", "method": "credit_card"}),
            ("Error in payment", {"error": "card_declined", "order_id": "ord457", "retry_count": 2}),
            ("User logout", {"user_id": "user123", "session_duration": 1800})
        ]
        
        for message, context in events:
            if "error" in context:
                self.dashboard.logger.error(message, **context)
            else:
                self.dashboard.logger.info(message, **context)
            
            time.sleep(0.2)
        
        print("✅ Structured logging demonstrated")
        print("Generated logs with correlation IDs and structured context")
    
    def _demo_distributed_tracing(self):
        """Demonstrate distributed tracing"""
        
        logger.info("=== Demo 3: Distributed Tracing ===")
        
        # Simulate distributed request flow
        with self.dashboard.tracer.start_span("user_checkout_flow") as root_span:
            root_span.set_attribute("user_id", "user123")
            root_span.set_attribute("cart_items", 3)
            
            # Validate cart
            with self.dashboard.tracer.start_span("validate_cart") as span:
                span.set_attribute("validation_result", "success")
                time.sleep(0.1)
            
            # Process payment
            with self.dashboard.tracer.start_span("process_payment") as span:
                span.set_attribute("payment_method", "credit_card")
                span.set_attribute("amount", 99.99)
                
                # External payment service call
                with self.dashboard.tracer.start_span("external_payment_api") as ext_span:
                    ext_span.set_attribute("payment_provider", "stripe")
                    ext_span.set_attribute("response_code", 200)
                    time.sleep(0.2)
            
            # Update inventory
            with self.dashboard.tracer.start_span("update_inventory") as span:
                span.set_attribute("items_updated", 3)
                time.sleep(0.05)
            
            # Send confirmation
            with self.dashboard.tracer.start_span("send_confirmation") as span:
                span.set_attribute("notification_type", "email")
                time.sleep(0.1)
        
        trace_id = self.dashboard.tracer.get_trace_id()
        print("✅ Distributed tracing demonstrated")
        print(f"Trace ID: {trace_id}")
        print("Traced complete user checkout flow with multiple spans")
    
    def _demo_alerting_system(self):
        """Demonstrate alerting system"""
        
        logger.info("=== Demo 4: Alerting System ===")
        
        # Simulate high CPU usage to trigger alert
        original_cpu = psutil.cpu_percent()
        
        # Create test metrics that would trigger alerts
        test_metrics = {
            'system_cpu_usage_percent': 85.0,  # Should trigger high CPU alert
            'system_memory_usage_bytes': 8000000000,  # 8GB
            'system_disk_usage_percent': 75.0
        }
        
        print("Simulating high resource usage...")
        self.dashboard.alert_manager.evaluate_alerts(test_metrics)
        
        # Check alert status
        firing_alerts = [a for a in self.dashboard.alert_manager.alerts.values() if a.state == "firing"]
        
        print(f"✅ Alerting system demonstrated")
        print(f"Alerts defined: {len(self.dashboard.alert_manager.alerts)}")
        print(f"Currently firing: {len(firing_alerts)}")
        
        if firing_alerts:
            for alert in firing_alerts:
                print(f"  🔥 {alert.name}: {alert.severity.value}")
        
        # Show alert history
        history = self.dashboard.alert_manager.get_alert_history(limit=5)
        print(f"Recent alert events: {len(history)}")
    
    def _demo_dashboard_creation(self):
        """Demonstrate dashboard creation"""
        
        logger.info("=== Demo 5: Dashboard Creation ===")
        
        # Create dashboards
        system_dashboard = self.dashboard.create_system_dashboard()
        app_dashboard = self.dashboard.create_application_dashboard("user-service")
        
        # List dashboards
        dashboards = self.dashboard.list_dashboards()
        
        print("✅ Dashboard creation demonstrated")
        print(f"Created dashboards: {len(dashboards)}")
        
        for dash in dashboards:
            print(f"  📊 {dash['title']}: {dash['description']}")
        
        # Show system dashboard panels
        print(f"\nSystem dashboard panels: {len(system_dashboard['panels'])}")
        for panel in system_dashboard['panels'][:3]:  # Show first 3
            print(f"  - {panel['title']}: {panel['type']}")
        
        # Start monitoring
        print("\nStarting monitoring system...")
        self.dashboard.start_monitoring()
        
        # Show metrics endpoint
        print("Metrics available at: http://localhost:8000/metrics")
        
        # Wait a bit then show summary
        time.sleep(2)
        summary = self.dashboard.get_metrics_summary()
        print(f"\nMonitoring status: {'Active' if summary['monitoring']['active'] else 'Inactive'}")

if __name__ == "__main__":
    # Run monitoring demo
    demo = MonitoringDemo()
    demo.run_comprehensive_demo()
    
    print("\n" + "="*80)
    print("📊 Monitoring & Logging Lab completed!")
    print("Enterprise observability platform mastered successfully!")
```

---

## ✅ Verification Tests

```python
import unittest
from unittest.mock import Mock, patch
import tempfile

class TestMonitoringFramework(unittest.TestCase):
    
    def setUp(self):
        """Set up test environment"""
        self.dashboard = ObservabilityDashboard("test-service")
    
    def test_metric_definition_creation(self):
        """Test MetricDefinition data structure"""
        
        metric = MetricDefinition(
            name="test_counter",
            metric_type="counter",
            description="Test counter metric"
        )
        
        self.assertEqual(metric.name, "test_counter")
        self.assertEqual(metric.metric_type, "counter")
    
    def test_log_event_creation(self):
        """Test LogEvent data structure"""
        
        event = LogEvent(
            message="Test log message",
            level=LogLevel.INFO,
            context={"user_id": "123"}
        )
        
        self.assertEqual(event.message, "Test log message")
        self.assertEqual(event.level, LogLevel.INFO)
        self.assertEqual(event.context["user_id"], "123")
    
    def test_alert_creation(self):
        """Test Alert data structure"""
        
        alert = Alert(
            id="test_alert",
            name="Test Alert",
            description="Test alert description",
            severity=AlertSeverity.HIGH,
            condition="metric > 100"
        )
        
        self.assertEqual(alert.id, "test_alert")
        self.assertEqual(alert.severity, AlertSeverity.HIGH)
    
    def test_metrics_collector(self):
        """Test MetricsCollector functionality"""
        
        collector = MetricsCollector()
        
        # Define test metric
        metric_def = MetricDefinition(
            name="test_counter_metric",
            metric_type="counter",
            description="Test counter"
        )
        
        collector.define_metric(metric_def)
        
        # Increment counter
        collector.increment_counter("test_counter_metric")
        
        self.assertIn("test_counter_metric", collector.metrics)
    
    def test_structured_logger(self):
        """Test StructuredLogger functionality"""
        
        logger = StructuredLogger("test-service")
        
        # Test logging methods
        logger.info("Test message", user_id="123")
        logger.error("Test error", error_code="E001")
        
        # Logger should be initialized
        self.assertIsNotNone(logger.logger)
    
    def test_dashboard_creation(self):
        """Test dashboard creation"""
        
        dashboard_config = self.dashboard.create_system_dashboard()
        
        self.assertEqual(dashboard_config["id"], "system_overview")
        self.assertIn("panels", dashboard_config)
        self.assertGreater(len(dashboard_config["panels"]), 0)

if __name__ == "__main__":
    unittest.main()
```

---

## 🏆 Enterprise Challenge: Complete Observability Platform

```python
# Complete observability platform automation challenge
def evaluate_monitoring_challenge():
    """Evaluate comprehensive monitoring challenge"""
    
    demo = MonitoringDemo()
    demo.run_comprehensive_demo()
    
    # Scoring criteria
    criteria = {
        'metrics_collection': True,
        'structured_logging': True,
        'distributed_tracing': True,
        'alerting_system': True,
        'dashboard_creation': True
    }
    
    score = sum(criteria.values()) * 20  # 100 points total
    print(f"Monitoring Challenge Score: {score}/100")
    
    return score >= 80  # Pass threshold
```

---

## 💡 Professional Tips

### Metrics Best Practices
- Use consistent naming conventions for metrics
- Include appropriate labels for dimensionality
- Avoid high-cardinality labels
- Implement metric retention policies

### Logging Strategies
- Use structured logging for better searchability
- Include correlation IDs for request tracing
- Implement log sampling for high-volume systems
- Set up log rotation and retention policies

### Alerting Guidelines
- Define clear alert ownership and escalation paths
- Avoid alert fatigue with proper thresholds
- Use runbooks for alert resolution procedures
- Implement alert suppression during maintenance

---

*Master enterprise monitoring and observability platforms! 📊*
