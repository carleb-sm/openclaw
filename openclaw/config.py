"""
Configuration management for Open Claw
"""
import os
from typing import Optional

from pydantic import BaseSettings, Field

class BotConfig(BaseSettings):
    """Bot configuration with safety defaults"""
    
    # Telegram Bot Token
    telegram_token: str = Field(..., env='TELEGRAM_TOKEN')
    
    # Resource Limits
    max_cpu_percent: float = Field(default=80.0, env='MAX_CPU_PERCENT')
    max_memory_percent: float = Field(default=70.0, env='MAX_MEMORY_PERCENT')
    max_disk_percent: float = Field(default=90.0, env='MAX_DISK_PERCENT')
    
    # Rate Limiting
    rate_limit_messages: int = Field(default=30, env='RATE_LIMIT_MESSAGES')
    rate_limit_period: int = Field(default=60, env='RATE_LIMIT_PERIOD')  # seconds
    
    # Monitoring
    health_check_interval: int = Field(default=60, env='HEALTH_CHECK_INTERVAL')  # seconds
    metrics_port: int = Field(default=9090, env='METRICS_PORT')
    
    # Logging
    log_level: str = Field(default='INFO', env='LOG_LEVEL')
    log_file: Optional[str] = Field(default='openclaw.log', env='LOG_FILE')
    
    # Safety
    allowed_users: list[int] = Field(default=[], env='ALLOWED_USERS')
    max_message_length: int = Field(default=4096, env='MAX_MESSAGE_LENGTH')
    command_timeout: int = Field(default=30, env='COMMAND_TIMEOUT')  # seconds
    
    class Config:
        env_file = '.env'
        case_sensitive = False