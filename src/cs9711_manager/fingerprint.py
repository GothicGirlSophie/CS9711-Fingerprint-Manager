"""Read-only fingerprint service diagnostics."""

import getpass
import shutil
import subprocess


def check_fprintd() -> tuple[str, str]:
    """Check fprintd availability and query enrolled fingerprints."""
    command = shutil.which("fprintd-list")

    if not command:
        return (
            "Nicht verfügbar",
            "Das Programm fprintd-list wurde nicht gefunden.",
        )

    try:
        result = subprocess.run(
            [command, getpass.getuser()],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )

        output = (result.stdout + result.stderr).strip()

        if result.returncode == 0:
            return (
                "Erreichbar",
                output or "fprintd hat die Anfrage beantwortet.",
            )

        return (
            "Keine erfolgreiche Abfrage",
            output or f"fprintd-list beendete sich mit Code {result.returncode}.",
        )

    except subprocess.TimeoutExpired:
        return (
            "Zeitüberschreitung",
            "Die Anfrage an fprintd hat länger als 10 Sekunden gedauert.",
        )

    except OSError as error:
        return (
            "Fehler",
            str(error),
        )
