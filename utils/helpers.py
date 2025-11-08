# utils/helpers.py
"""
Helper utilities for Module 3
"""

import os
import json
from datetime import datetime


def create_directory(path):
    """Create directory if it doesn't exist"""
    os.makedirs(path, exist_ok=True)


def get_timestamp():
    """Get current timestamp as ISO string"""
    return datetime.now().isoformat()


def log_operation(operation: str, status: str, details: dict = None):
    """Log an operation for audit trail"""
    log_entry = {
        'timestamp': get_timestamp(),
        'operation': operation,
        'status': status,
        'details': details or {}
    }
    
    # Create logs directory
    create_directory('logs')
    
    # Append to log file
    with open('logs/operations.json', 'a') as f:
        json.dump(log_entry, f)
        f.write('\n')


def format_bytes_with_precision(bytes_size, precision=2):
    """Format bytes with precision"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes_size < 1024:
            return f"{bytes_size:.{precision}f} {unit}"
        bytes_size /= 1024
    return f"{bytes_size:.{precision}f} PB"
