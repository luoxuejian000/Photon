"""审计日志 —— 实践介入论透明化要求"""
import json, time
from pathlib import Path

class AuditLogger:
    def __init__(self, log_path: str = "audit.jsonl"):
        self.log_path = Path(log_path)

    def log(self, event_type: str, data: dict):
        entry = {"timestamp": time.time(), "type": event_type, "data": data}
        with open(self.log_path, 'a') as f:
            f.write(json.dumps(entry, default=str) + '\n')
