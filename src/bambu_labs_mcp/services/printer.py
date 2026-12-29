import bambulabs_api as bambu
import uuid as guid

class PrinterService:
    def __init__(self, 
        ip_address: str, 
        serial_number: str, 
        access_code: str,
        name: optional[str] = None
    ) -> None:
        self.id = guid.uuid4()
        self.name = name

        self._ip_address = ip_address
        self._serial_number = serial_number
        self._access_code = access_code