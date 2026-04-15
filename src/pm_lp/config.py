from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


TRUE_VALUES = {"1", "true", "yes", "on"}


def env_bool(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in TRUE_VALUES


def load_dotenv(path: str = ".env") -> None:
    env_path = Path(path)
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


@dataclass(frozen=True)
class Settings:
    project_name: str = "pm_lp"
    app_env: str = "development"
    log_level: str = "INFO"
    dry_run: bool = True
    clob_api_url: str = "https://clob.polymarket.com"
    gamma_api_url: str = "https://gamma-api.polymarket.com"
    enable_trading: bool = False
    enable_live_orders: bool = False
    enable_simulation: bool = True

    @classmethod
    def from_env(cls, env_file: str = ".env") -> "Settings":
        load_dotenv(env_file)
        return cls(
            project_name=os.getenv("PROJECT_NAME", cls.project_name),
            app_env=os.getenv("APP_ENV", cls.app_env),
            log_level=os.getenv("LOG_LEVEL", cls.log_level),
            dry_run=env_bool("DRY_RUN", cls.dry_run),
            clob_api_url=os.getenv("CLOB_API_URL", cls.clob_api_url),
            gamma_api_url=os.getenv("GAMMA_API_URL", cls.gamma_api_url),
            enable_trading=env_bool("ENABLE_TRADING", cls.enable_trading),
            enable_live_orders=env_bool("ENABLE_LIVE_ORDERS", cls.enable_live_orders),
            enable_simulation=env_bool("ENABLE_SIMULATION", cls.enable_simulation),
        )
