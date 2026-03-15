# Open Claw

A secure and monitored Telegram bot implementation with comprehensive safety features and monitoring capabilities.

## System Requirements

- Python 3.8 or higher
- 1GB RAM minimum (2GB recommended)
- 500MB free disk space
- Internet connectivity for Telegram API access

## Features

- Secure Telegram bot implementation with rate limiting
- Comprehensive resource monitoring and alerts
- Prometheus metrics integration
- Audit logging and error tracking
- Graceful shutdown handling
- Health check endpoints

## Quick Start

1. Clone the repository:
```bash
git clone https://github.com/your-username/openclaw.git
cd openclaw
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Unix/MacOS:
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -e .
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your Telegram bot token and settings
```

5. Run the bot:
```bash
python main.py
```

## Safety Features

### Resource Monitoring
- CPU usage limits (default: 80%)
- Memory usage limits (default: 70%)
- Disk space monitoring (default: 90%)
- Prometheus metrics export

### Rate Limiting
- Message rate limiting per user
- Configurable time windows
- Automatic user blocking on limit breach

### Security
- Environment-based configuration
- Input validation and sanitization
- Error handling and recovery
- Audit logging

## Configuration

Edit `.env` file to configure:

```ini
# Telegram Bot Configuration
TELEGRAM_TOKEN=your_bot_token_here

# Resource Limits
MAX_CPU_PERCENT=80.0
MAX_MEMORY_PERCENT=70.0
MAX_DISK_PERCENT=90.0

# Rate Limiting
RATE_LIMIT_MESSAGES=30
RATE_LIMIT_PERIOD=60
```

See `.env.example` for all available options.

## Monitoring

### Health Checks
Access health status via the `/health` command in Telegram.

### Prometheus Metrics
Metrics are exposed on port 9090 (configurable):
- CPU usage
- Memory usage
- Disk usage
- Message counts
- Error rates

## Development

### Running Tests
```bash
python -m pytest tests/
```

### Adding Commands
1. Add command handler in `openclaw/bot.py`
2. Register in `OpenClawBot.setup()`
3. Add tests in `tests/test_bot.py`

## Troubleshooting

### Common Issues

1. Bot not responding:
   - Check Telegram token
   - Verify internet connection
   - Check resource limits

2. High resource usage:
   - Adjust limits in .env
   - Check monitoring metrics
   - Review audit logs

### Rollback Procedure

1. Stop the bot:
   ```bash
   # Press Ctrl+C or send SIGTERM
   ```
2. Restore previous .env:
   ```bash
   cp .env.backup .env
   ```
3. Restart the bot

## License

MIT License - See LICENSE file for details