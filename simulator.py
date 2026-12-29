"""Publica os seis eventos simulados do Lab 4 no broker MQTT."""

import logging
import os
import time

import paho.mqtt.client as mqtt

from pipeline.demo import build_demo_messages

STUDENT_ID = "1619"
TOPIC = "lab4/1619/events"


def configure_logging() -> logging.Logger:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s [ingestao-1619] %(message)s",
        force=True,
    )
    return logging.getLogger("ingestao-1619")


def main() -> None:
    logger = configure_logging()
    host = os.getenv("MQTT_HOST", "localhost")
    port = int(os.getenv("MQTT_PORT", "1883"))
    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2,
        client_id="iot-simulator-1619",
        protocol=mqtt.MQTTv311,
    )

    logger.info("START device_id=device-1619 broker=%s:%s topic=%s", host, port, TOPIC)
    try:
        client.connect(host, port, keepalive=60)
        client.loop_start()
        deadline = time.monotonic() + 15
        while not client.is_connected() and time.monotonic() < deadline:
            time.sleep(0.1)
        if not client.is_connected():
            raise TimeoutError("não foi possível conectar ao broker MQTT")

        messages = build_demo_messages()
        for sequence, payload in enumerate(messages, start=1):
            info = client.publish(TOPIC, payload=payload, qos=1, retain=False)
            info.wait_for_publish(timeout=10)
            if not info.is_published():
                raise TimeoutError(f"publicação não confirmada na sequência {sequence}")
            import json
            event = json.loads(payload)
            marker = "duplicate" if sequence == 5 else "invalid" if sequence == 6 else "normal"
            logger.info(
                "PUBLISHED sequence=%s event_id=%s kind=%s qos=1 payload=%s",
                sequence,
                event.get("event_id"),
                marker,
                payload,
            )
        logger.info("FINISHED published=%s student_id=%s", len(messages), STUDENT_ID)
    finally:
        if client.is_connected():
            client.disconnect()
        client.loop_stop()


if __name__ == "__main__":
    main()
