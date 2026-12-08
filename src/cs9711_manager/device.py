"""USB device detection for the Chipsailing CS9711 fingerprint sensor."""

from dataclasses import dataclass
import shutil
import subprocess


@dataclass
class DeviceStatus:
    detected: bool
    name: str
    details: str


def detect_cs9711() -> DeviceStatus:
    """Check whether the CS9711 USB device is connected."""
    lsusb = shutil.which("lsusb")

    if not lsusb:
        return DeviceStatus(
            detected=False,
            name="Unbekannt",
            details="Das Programm 'lsusb' wurde nicht gefunden.",
        )

    try:
        result = subprocess.run(
            [lsusb, "-d", "2541:0236"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )

        output = result.stdout.strip()

        if output:
            return DeviceStatus(
                detected=True,
                name="Chipsailing CS9711",
                details=output,
            )

        return DeviceStatus(
            detected=False,
            name="Nicht gefunden",
            details="Kein CS9711-Gerät mit USB-ID 2541:0236 erkannt.",
        )

    except (subprocess.TimeoutExpired, OSError) as error:
        return DeviceStatus(
            detected=False,
            name="Prüfung fehlgeschlagen",
            details=str(error),
        )
