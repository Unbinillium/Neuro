from pydantic_settings import SettingsConfigDict, BaseSettings


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        extra='ignore',
        env_file='.env'
    )
    BASE_ROUTE: str = '/api/v1'
    BASE_OLLAMA_MODEL: str = 'qwen3:4b'
    OLLAMA_MODEL: str = 'qwen3-short-thinker'
    OLLAMA_MODEL_CONTEXT: str = ''


settings = Settings()
