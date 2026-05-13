from typing import Literal
from pydantic_settings import BaseSettings, SettingsConfigDict


type Fmts = Literal["simple", "rich", "default", "minimal"]


class LogSettings(BaseSettings):

    fmt   : Fmts = "rich"
    level : str  = "INFO"
    
    to_file    : bool = True
    to_console : bool = True

    model_config = SettingsConfigDict(
        env_file=".env", 
        extra="ignore", 
        env_prefix="LOG_"
    )


class RFHSettings(BaseSettings):
    
    fmt   : Fmts = "simple"
    level : str  = "DEBUG"
    
    filename    : str   = "logs/app.log"
    maxBytes    : int   = 5_000_000
    backupCount : int   = 3
    encoding    : str   = "utf8"
    mode        : str   = "a"
    delay       : bool  = False
    errors      : str | None = None

    model_config = SettingsConfigDict(
        env_file=".env", 
        extra="ignore", 
        env_prefix="RFH_"
    )
