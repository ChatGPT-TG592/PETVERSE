from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    app_secret_key: str = "development-only-change-me"
    database_url: str = "sqlite+aiosqlite:///./petverse-dev.db"
    cors_origins: str = "http://localhost:5173"

    nvidia_api_key: str | None = None
    nvidia_base_url: str = "https://integrate.api.nvidia.com/v1"
    nvidia_model: str = "nvidia/nemotron-3.5-lightning-30b-a3b"
    nvidia_fallback_model: str = "nvidia/nemotron-3.5-bolt-e4b"
    nvidia_timeout_seconds: float = 30.0
    nvidia_max_tokens: int = 256
    nvidia_temperature: float = 0.8

    yunohost_sso_enabled: bool = False
    yunohost_sso_url: str = "https://yunohost.example.com"
    yunohost_ldap_uri: str = "ldap://localhost:389"
    yunohost_ldap_bind_dn: str = ""
    yunohost_ldap_bind_password: str = ""
    yunohost_ldap_user_base: str = "ou=users,dc=yunohost,dc=org"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()