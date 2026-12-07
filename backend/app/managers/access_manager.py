"""Access control manager: processes card reads and controls door relay."""

from app.drivers.base import CardReaderDriver, RelayDriver


class AccessManager:
    """Evaluates card reads and controls the door relay."""

    def __init__(self, card_reader: CardReaderDriver, relay: RelayDriver) -> None:
        self._card_reader = card_reader
        self._relay = relay

    def process_card(self, card_id: str, is_authorized: bool) -> bool:
        """Record the scanned card and open the door relay when authorised."""
        self._card_reader.write(card_id)
        if is_authorized:
            self._relay.write(True)
            return True
        return False

    def open_door(self) -> None:
        """Energize the door relay."""
        self._relay.write(True)

    def close_door(self) -> None:
        """De-energize the door relay."""
        self._relay.write(False)

    def is_door_open(self) -> bool:
        """Return whether the door relay is currently open."""
        return self._relay.read()
