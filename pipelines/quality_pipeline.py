import json
import os
from datetime import datetime
from app.config import Config
from app.logging_config import setup_logging

logger = setup_logging()

class QualityPipeline:
    def __init__(self, topic: str):
        self.report = {
            "topic": topic,
            "start_time": datetime.now().isoformat(),
            "end_time": None,
            "total_runtime": None,
            "config": {
                "cost_mode": Config.COST_MODE,
                "quality_mode": Config.QUALITY_MODE
            },
            "providers_used": [],
            "cache_hits": 0,
            "failed_steps": [],
            "retries": 0,
            "generated_files": [],
            "final_output": None,
            "warnings": [],
            "errors": []
        }
        self.start_tick = datetime.now()

    def log_provider(self, provider_name: str):
        if provider_name not in self.report["providers_used"]:
            self.report["providers_used"].append(provider_name)

    def log_cache_hit(self):
        self.report["cache_hits"] += 1

    def log_failure(self, step: str, error: str):
        self.report["failed_steps"].append({"step": step, "error": error})
        self.report["errors"].append(f"{step}: {error}")

    def log_warning(self, warning: str):
        self.report["warnings"].append(warning)

    def log_retry(self):
        self.report["retries"] += 1

    def log_file(self, file_path: str):
        self.report["generated_files"].append(file_path)

    def set_final_output(self, file_path: str):
        self.report["final_output"] = file_path

    def save_report(self):
        self.report["end_time"] = datetime.now().isoformat()
        self.report["total_runtime"] = str(datetime.now() - self.start_tick)
        
        reports_dir = os.path.join(Config.OUTPUT_DIR, "reports")
        os.makedirs(reports_dir, exist_ok=True)
        report_path = os.path.join(reports_dir, "run_report.json")
        with open(report_path, "w", encoding="utf-8") as f:
            json.dump(self.report, f, indent=2)
        logger.info(f"Quality report saved to {report_path}")
