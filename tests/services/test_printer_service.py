from unittest.mock import Mock

import pytest
from bambulabs_api import Printer

from bambu_labs_mcp.services.printer_service import PrinterService


@pytest.fixture
def client():
    return Mock(spec=Printer)

def test_printer_has_default_name(client):
    service = PrinterService(client)
    assert service.name == "My Printer"

def test_printer_can_have_custom_name(client):
    service = PrinterService(client, name="Custom Printer")
    assert service.name == "Custom Printer"

def test_turns_light_on(client):
    service = PrinterService(client)
    
    service.set_light(True)

    client.connect.assert_called_once()
