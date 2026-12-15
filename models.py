import math
import re


class InvalidStatusError(Exception):
    """Raised when a parcel status change is not allowed."""


class Parcel:
    """Base class for all parcels."""

    service = None
    _NEXT_STATUS = {
        "BOOKED": "IN_TRANSIT",
        "IN_TRANSIT": "OUT_FOR_DELIVERY",
        "OUT_FOR_DELIVERY": "DELIVERED",
    }

    def __init__(self, parcel_id, sender, destination, weight_kg):
        if not isinstance(parcel_id, str) or not re.fullmatch(r"VPS\d{4}", parcel_id):
            raise ValueError(f"Invalid parcel id: {parcel_id}")
        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender must not be empty")
        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination must not be empty")
        # bool is a subclass of int, so reject it explicitly
        if isinstance(weight_kg, bool) or not isinstance(weight_kg, (int, float)):
            raise ValueError(f"Weight must be a number: {weight_kg!r}")
        if not (0 < weight_kg <= 30):
            raise ValueError(f"Weight must be more than 0 and at most 30 kg: {weight_kg}")

        self.parcel_id = parcel_id
        self.sender = sender
        self.destination = destination
        self.weight_kg = weight_kg
        self.status = "BOOKED"
        self.history = ["BOOKED"]

    def billable_kg(self):
        """Weight rounded UP to the next whole kg, minimum 1 kg."""
        return max(1, math.ceil(self.weight_kg))

    def charge(self):
        """Price of the parcel; each subclass overrides this."""
        raise NotImplementedError

    def advance(self):
        """Move to the next status in the delivery chain."""
        if self.status not in self._NEXT_STATUS:
            raise InvalidStatusError(f"Cannot advance a {self.status} parcel")
        self.status = self._NEXT_STATUS[self.status]
        self.history.append(self.status)

    def mark_returned(self):
        """Mark as RETURNED; allowed only from IN_TRANSIT or OUT_FOR_DELIVERY."""
        if self.status not in ("IN_TRANSIT", "OUT_FOR_DELIVERY"):
            raise InvalidStatusError(f"Cannot return a {self.status} parcel")
        self.status = "RETURNED"
        self.history.append(self.status)