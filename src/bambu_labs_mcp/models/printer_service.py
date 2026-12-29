from dataclasses import dataclass


@dataclass(frozen=True)
class PrinterStatus:
    is_connected: bool
    is_printing: bool
    current_job: str | None
    progress_percent: float | None
    minutes_remaining: float | None
    bed_temperature: float | None
    nozzle_temperature: float | None
    light_on: bool | None

