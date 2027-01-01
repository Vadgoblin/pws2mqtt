import json
from typing import Dict, Any

import paho.mqtt.client as mqtt
from paho.mqtt.enums import CallbackAPIVersion

from flatten_dict import flatten_dict
from mqtt_payload_format import MQTTPayloadFormat


class MQTT_Client:
    def __init__(self, host:str, port: int, payload_format: MQTTPayloadFormat, keepalive:int = 10):
        self._payload_format = payload_format
        self._is_connected: bool = False

        self._mqtt_client = mqtt.Client(CallbackAPIVersion.VERSION2)
        self._mqtt_client.on_connect = self._connect_callback
        self._mqtt_client.on_disconnect = self._disconnect_callback
        self._mqtt_client.reconnect_delay_set(min_delay=1, max_delay=10)
        self._mqtt_client.connect_async(host, port, keepalive)
        self._mqtt_client.loop_start()

    def _connect_callback(self, client, userdata, flags, reason_code, properties):
        self._is_connected = True
        print(f"Connected to MQTT broker. Result code: {reason_code}")

    def _disconnect_callback(self, client, userdata, disconnect_flags, reason_code, properties):
        self._is_connected = False
        print("Disconnected from MQTT broker. Result code:", reason_code)

    def is_connected(self):
        return self._is_connected

    def send_data(self, topic_prefix: str, payload: Dict[str, Any]):
        match self._payload_format:
            case MQTTPayloadFormat.JSON:
                mqtt_message = json.dumps(payload)
                self._mqtt_client.publish(topic_prefix, mqtt_message)

            case MQTTPayloadFormat.JSON_FLAT:
                payload_flat = flatten_dict(payload)
                mqtt_message = json.dumps(payload_flat)
                self._mqtt_client.publish(topic_prefix, mqtt_message)

            case MQTTPayloadFormat.INDIVIDUAL:
                payload_flat = flatten_dict(payload, sep='/')
                for key, value in payload_flat.items():
                    self._mqtt_client.publish(f"{topic_prefix}/{key}", str(value))

            case MQTTPayloadFormat.INDIVIDUAL_FLAT:
                payload_flat = flatten_dict(payload, sep='.')
                for key, value in payload_flat.items():
                    self._mqtt_client.publish(f"{topic_prefix}/{key}", str(value))

            case _ as unreachable:
                assert_never(unreachable)
