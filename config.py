from typing import Annotated

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings

from mqtt_payload_format import MQTTPayloadFormat


class Config(BaseSettings):
    listen_host: str | None = Field(default="0.0.0.0", min_length=1)
    listen_port: Annotated[int, Field(ge=1, le=65535)] = 8000

    mqtt_host: str
    mqtt_port: Annotated[int, Field(ge=1, le=65535)]
    mqtt_payload_format: MQTTPayloadFormat = MQTTPayloadFormat.JSON

    @field_validator("host", mode="before")
    @classmethod
    def default_empty_host(cls, v: object) -> object:
        if v is None:
            return "0.0.0.0"
        if isinstance(v, str):
            stripped = v.strip()
            return stripped or "0.0.0.0"
        return v

    @field_validator("mqtt_payload_format", mode="before")
    @classmethod
    def normalize_payload_format(cls, v: object) -> object:
        if isinstance(v, str):
            return v.strip().lower()
        return v