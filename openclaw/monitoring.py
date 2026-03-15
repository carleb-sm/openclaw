"""
Monitoring and health check implementation for Open Claw
"""
import logging
import threading
import time
from typing import Dict

import psutil
from prometheus_client import Counter, Gauge, start_http_server

from .config import BotConfig

logger = logging.getLogger(__name__)

class ResourceMonitor:
    """System resource monitoring"""
    
    def __init__(self):
        self.config = BotConfig()
        self.running = False
        self.monitor_thread: threading.Thread = None
        
        # Prometheus metrics
        self.cpu_usage = Gauge('openclaw_cpu_usage_percent', 'CPU usage percentage')
        self.memory_usage = Gauge('openclaw_memory_usage_percent', 'Memory usage percentage')
        self.disk_usage = Gauge('openclaw_disk_usage_percent', 'Disk usage percentage')
        self.message_counter = Counter('openclaw_messages_total', 'Total messages processed')
        
        # Start Prometheus metrics server
        start_http_server(self.config.metrics_port)
    
    def check_resources(self) -> Dict[str, float]:
        """Get current resource usage"""
        cpu_percent = psutil.cpu_percent()
        memory_percent = psutil.virtual_memory().percent
        disk_percent = psutil.disk_usage('/').percent
        
        # Update Prometheus metrics
        self.cpu_usage.set(cpu_percent)
        self.memory_usage.set(memory_percent)
        self.disk_usage.set(disk_percent)
        
        return {
            'cpu_percent': cpu_percent,
            'memory_percent': memory_percent,
            'disk_percent': disk_percent
        }
    
    def monitor_loop(self):
        """Continuous monitoring loop"""
        while self.running:
            try:
                usage = self.check_resources()
                
                # Check against limits
                if usage['cpu_percent'] > self.config.max_cpu_percent:
                    logger.warning(f"CPU usage critical: {usage['cpu_percent']}%")
                
                if usage['memory_percent'] > self.config.max_memory_percent:
                    logger.warning(f"Memory usage critical: {usage['memory_percent']}%")
                
                if usage['disk_percent'] > self.config.max_disk_percent:
                    logger.warning(f"Disk usage critical: {usage['disk_percent']}%")
                
                time.sleep(self.config.health_check_interval)
            except Exception as e:
                logger.error(f"Error in resource monitoring: {e}")
                time.sleep(5)  # Brief pause before retry
    
    def start(self):
        """Start resource monitoring"""
        self.running = True
        self.monitor_thread = threading.Thread(target=self.monitor_loop)
        self.monitor_thread.daemon = True
        self.monitor_thread.start()
        logger.info("Resource monitoring started")
    
    def stop(self):
        """Stop resource monitoring"""
        self.running = False
        if self.monitor_thread:
            self.monitor_thread.join()
        logger.info("Resource monitoring stopped")

class HealthCheck:
    """Health check implementation"""
    
    def __init__(self):
        self.config = BotConfig()
        self.resource_monitor = ResourceMonitor()
        self.start_time = time.time()
    
    def get_uptime(self) -> float:
        """Get bot uptime in seconds"""
        return time.time() - self.start_time
    
    async def get_status(self) -> str:
        """Get current health status"""
        resources = self.resource_monitor.check_resources()
        uptime = self.get_uptime()
        
        status = f"""
Health Check Status:
-------------------
Uptime: {uptime:.2f} seconds
CPU Usage: {resources['cpu_percent']}%
Memory Usage: {resources['memory_percent']}%
Disk Usage: {resources['disk_percent']}%
        """
        return status.strip()
    
    def start(self):
        """Start health monitoring"""
        self.resource_monitor.start()
        logger.info("Health monitoring started")
    
    def stop(self):
        """Stop health monitoring"""
        self.resource_monitor.stop()
        logger.info("Health monitoring stopped")