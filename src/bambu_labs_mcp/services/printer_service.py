import uuid
from bambulabs_api import Printer
from bambu_labs_mcp.models.printer_service import PrinterStatus

class PrinterService:
    def __init__(self, 
        client: Printer,
        name: str | None = "My Printer"
    ) -> None:
        self.name = name
        self._client = client

    def get_status(self) -> PrinterStatus:
        """Get the current status of the printer."""
        self._client.connect()
        status = PrinterStatus(
            is_connected=self._client.is_connected,
            is_printing=self._client.is_printing,
            current_job=self._client.current_job,
            progress_percent=self._client.progress_percent,
            minutes_remaining=self._client.minutes_remaining,
            bed_temperature=self._client.bed_temperature,
            nozzle_temperature=self._client.nozzle_temperature,
            light_on=self._client.light_on
        )

        self._client.disconnect()
        return status

    def start_print(self, file_path: str) -> None:
        """Start a print job with the given file path."""
        pass

    def stop_print(self) -> None:
        """Stop the current print job."""
        pass

    def set_light(self, on: bool) -> None:
        """Turn the printer light on or off."""
        self._client.connect()
        self._client.set_light(on)
        self._client.disconnect()


    def get_snapshot(self) -> bytes:
        """Get a snapshot from the printer's camera."""
        self._client.connect()
        self._client.camera_start()
        snapshot = self._client.camera_snapshot()
        self._client.camera_stop()
        self._client.disconnect()
        return snapshot

