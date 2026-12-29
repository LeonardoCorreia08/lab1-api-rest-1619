"""Consumidor MQTT com processamento idempotente para o device 1619."""

import logging
import os
from pathlib import Path
import time

import paho.mqtt.client as mqtt

from pipeline.processor import process_raw_message

TOPIC = "lab4/1619/events"
READY_FILE = Path(os.getenv("READY_FILE", "/tmp/consumer-1619.ready"))


def configure_logging() -> logging.Logger:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s [processamento-1619] %(message)s",
        force=True,
    )
    return logging.getLogger("processamento-1619")


def main() -> None:
    logger = configure_logging()
    host = os.getenv("MQTT_HOST", "localhost")
    port = int(os.getenv("MQTT_PORT", "1883"))
    try:
        READY_FILE.unlink(missing_ok=True)
    except OSError:
        pass

    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2,
        client_id="iot-consumer-1619",
        protocol=mqtt.MQTTv311,
    )

    def on_connect(client, userdata, flags, reason_code, properties):
        if int(reason_code) != 0:
            logger.error("MQTT_CONNECT_FAILED reason=%s", reason_code)
            return
        result, _ = client.subscribe(TOPIC, qos=1)
        if result == mqtt.MQTT_ERR_SUCCESS:
            READY_FILE.parent.mkdir(parents=True, exist_ok=True)
            READY_FILE.write_text("ready", encoding="utf-8")
            logger.info("SUBSCRIBED topic=%s qos=1 device_id=device-1619", TOPIC)
        else:
            logger.error("SUBSCRIBE_FAILED topic=%s result=%s", TOPIC, result)

    def on_message(client, userdata, message):
        result = process_raw_message(message.payload)
        event_id = result.get("event_id") or "unknown"
        if result["status"] == "processed":
            logger.info("PROCESSED event_id=%s attempt_id=%s", event_id, result["attempt_id"])
        elif result["status"] == "duplicate":
            logger.warning(
                "DUPLICATE_IGNORED event_id=%s attempt_id=%s reason=%s",
                event_id,
                result["attempt_id"],
                result["reason"],
            )
        else:
            logger.error(
                "INVALID_QUARANTINED event_id=%s attempt_id=%s reason=%s payload=%s",
                event_id,
                result["attempt_id"],
                result["reason"],
                message.payload.decode("utf-8", errors="replace"),
            )

    client.on_connect = on_connect
    client.on_message = on_message
    logger.info("START host=%s port=%s topic=%s", host, port, TOPIC)

    while True:
        try:
            client.connect(host, port, keepalive=60)
            break
        except OSError as exc:
            logger.warning("MQTT_CONNECT_RETRY error=%s", exc)
            time.sleep(3)

    client.loop_forever()


if __name__ == "__main__":
    main()
