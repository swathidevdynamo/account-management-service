import logging
import sys
import os
import re
from datetime import datetime
from logging.handlers import TimedRotatingFileHandler
import structlog
from account_management_service.core.config import settings


class PlainTextFormatter(logging.Formatter):
    """Formatter that removes ANSI escape codes for clean file output"""
    ANSI_ESCAPE = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
    
    def format(self, record):
        # Get the formatted message
        msg = super().format(record)
        # Remove ANSI escape codes
        return self.ANSI_ESCAPE.sub('', msg)


def configure_logging() -> None: 
    """
    Configure logging with both console and file output.
    - Console: Colored, human-readable output
    - File: Clean text without ANSI codes, JSON format in production
    Log files are named: {SERVICE_NAME}_{YYYY-MM-DD}.log
    """
    # Create logs directory if it doesn't exist
    os.makedirs(settings.LOG_DIR, exist_ok=True)
    
    # Generate log filename with service name and date
    date_str = datetime.now().strftime("%Y-%m-%d")
    log_filename = f"{settings.SERVICE_NAME}_{date_str}.log"
    log_filepath = os.path.join(settings.LOG_DIR, log_filename)
    
    # Create root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, settings.LOG_LEVEL, logging.INFO))
    
    # Clear existing handlers
    root_logger.handlers.clear()
    
    # Common processors
    processors = [
        structlog.contextvars.merge_contextvars,
        structlog.processors.add_log_level,
        structlog.processors.TimeStamper(fmt='iso'),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
    ]
    
    # Determine renderer based on environment
    if settings.Config.env_file == ".env.prod":
        renderer = structlog.processors.JSONRenderer()
    else:
        renderer = structlog.dev.ConsoleRenderer()
    
    processors.append(renderer)
    
    # Configure structlog
    structlog.configure(
        processors=processors,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )
    
    # Console handler - colored output (ANSI codes preserved)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(getattr(logging, settings.LOG_LEVEL, logging.INFO))
    console_handler.setFormatter(logging.Formatter("%(message)s"))
    root_logger.addHandler(console_handler)
    
    # File handler - clean output (ANSI codes stripped)
    file_handler = TimedRotatingFileHandler(
        filename=log_filepath,
        when="midnight",
        interval=1,
        backupCount=30,
        encoding="utf-8"
    )
    file_handler.setLevel(getattr(logging, settings.LOG_LEVEL, logging.INFO))
    # Use PlainTextFormatter to strip ANSI codes
    file_handler.setFormatter(PlainTextFormatter("%(message)s"))
    # Custom namer for rotated files
    file_handler.namer = lambda name: name.replace(".log", "") + ".log"
    root_logger.addHandler(file_handler)

def get_logger(name: str):
    return structlog.get_logger(name)