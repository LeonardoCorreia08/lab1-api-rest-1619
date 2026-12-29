"""Espera a API mostrar o resultado das seis mensagens de teste."""

import json
import sys
import time
import urllib.error
import urllib.request

URL = "http://localhost:8080/api/v1/summary"
EXPECTED = {
    "total_received": 6,
    "processed": 4,
    "duplicates": 1,
    "invalid": 1,
    "quarantined": 1,
}
TIMEOUT_SECONDS = 45


def main() -> int:
    deadline = time.monotonic() + TIMEOUT_SECONDS
    last_summary = None

    while time.monotonic() < deadline:
        try:
            request = urllib.request.Request(URL, headers={"X-Student-ID": "1619"})
            with urllib.request.urlopen(request, timeout=3) as response:
                last_summary = json.load(response)

            if all(last_summary.get(key) == value for key, value in EXPECTED.items()):
                print(json.dumps(last_summary, ensure_ascii=False, indent=2))
                print("CENARIO_VALIDADO identificador=1619")
                return 0
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            print(f"AGUARDANDO_API: {exc}")

        time.sleep(0.5)

    print("TEMPO_ESGOTADO: as seis mensagens não foram processadas como esperado.", file=sys.stderr)
    if last_summary is not None:
        print(json.dumps(last_summary, ensure_ascii=False, indent=2), file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
