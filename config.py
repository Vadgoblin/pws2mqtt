from typing import Annotated

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings

from mqtt_payload_format import MQTTPayloadFormat


class Config(BaseSettings):
    mqtt_host: str = Field(min_length=1)
    mqtt_port: Annotated[int, Field(ge=1, le=65535)] = 1883
    mqtt_payload_format: MQTTPayloadFormat = MQTTPayloadFormat.JSON

    @field_validator("mqtt_payload_format", mode="before")
    @classmethod
    def normalize_payload_format(cls, v: object) -> object:
        if isinstance(v, str):
            return v.strip().lower()
        return v


config = Config()  # type: ignore[call-arg]
