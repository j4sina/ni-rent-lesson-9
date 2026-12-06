"""Data models for the apartment management system."""

import json
from pathlib import Path
from typing import Any

from pydantic import BaseModel


def _load_json_dict(file_path: str, label: str) -> dict[str, Any]:
    with Path(file_path).open(encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, dict):
        msg = f"Expected a dictionary of {label}"
        raise TypeError(msg)
    return data


def _load_json_list(file_path: str, label: str) -> list[Any]:
    with Path(file_path).open(encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list):
        msg = f"Expected a list of {label}"
        raise TypeError(msg)
    return data


class Parameters(BaseModel):
    """Configuration parameters for the apartment management system."""

    apartments_json_path: str = "data/apartments.json"
    tenants_json_path: str = "data/tenants.json"
    transfers_json_path: str = "data/transfers.json"
    bills_json_path: str = "data/bills.json"
    tenants_blacklist_json_path: str = "data/tenants_blacklist.json"
    apartment_events_json_path: str = "data/apartment_events.json"

    max_transfer_pln: float = 4500.0
    max_refund_pln: float = 2500.0


class Room(BaseModel):
    """A room model in the apartment."""

    name: str
    area_m2: float


class Apartment(BaseModel):
    """An apartment model containing details about the apartment and its rooms."""

    key: str
    name: str
    location: str
    area_m2: float
    rooms: dict[str, Room]

    @staticmethod
    def from_json_file(file_path: str) -> dict[str, "Apartment"]:
        """Load apartments from a JSON file and return Apartment instances."""
        data = _load_json_dict(file_path, "apartments")
        return {key: Apartment(**apartment) for key, apartment in data.items()}


class Tenant(BaseModel):
    """A tenant model in the apartment management system."""

    name: str
    apartment: str
    room: str
    rent_pln: float
    deposit_pln: float
    date_agreement_from: str
    date_agreement_to: str

    @staticmethod
    def from_json_file(file_path: str) -> dict[str, "Tenant"]:
        """Load tenants from a JSON file and return Tenant instances."""
        data = _load_json_dict(file_path, "tenants")
        return {key: Tenant(**tenant) for key, tenant in data.items()}


class TenantBlacklistEntry(BaseModel):
    """A blacklist entry for a tenant in the apartment management system."""

    tenant: str
    reason: str

    @staticmethod
    def from_json_file(file_path: str) -> list["TenantBlacklistEntry"]:
        """Load tenant blacklist entries from a JSON file."""
        data = _load_json_list(file_path, "blacklist entries")
        return [TenantBlacklistEntry(**entry) for entry in data]


class Transfer(BaseModel):
    """A transfer model representing a financial transaction."""

    amount_pln: float
    date: str
    settlement_year: int | None
    settlement_month: int | None
    tenant: str
    type: str | None = None

    @staticmethod
    def from_json_file(file_path: str) -> list["Transfer"]:
        """Load transfers from a JSON file and return Transfer instances."""
        data = _load_json_list(file_path, "transfers")
        return [Transfer(**transfer) for transfer in data]


class Bill(BaseModel):
    """A bill model representing a financial obligation."""

    amount_pln: float
    date_due: str
    apartment: str
    settlement_year: int
    settlement_month: int
    type: str

    @staticmethod
    def from_json_file(file_path: str) -> list["Bill"]:
        """Load bills from a JSON file and return Bill instances."""
        data = _load_json_list(file_path, "bills")
        return [Bill(**bill) for bill in data]


class ApartmentSettlement(BaseModel):
    """Apartment settlement model representing the monthly financial summary."""

    key: str
    apartment: str
    month: int
    year: int
    total_due_pln: float
    total_transfers_pln: float = 0.0
    balance_pln: float = 0.0


class TenantSettlement(BaseModel):
    """Tenant settlement model representing the monthly financial summary."""

    tenant: str
    apartment_settlement: str
    month: int
    year: int
    total_due_pln: float
    total_transfers_pln: float = 0.0
    balance_pln: float = 0.0


class ApartmentEvent(BaseModel):
    """An apartment event model representing an event or issue."""

    date: str
    apartment: str
    amount_pln: float | None = None
    tenant: str | None = None
    description: str
    solved: bool = False

    @staticmethod
    def from_json_file(file_path: str) -> list["ApartmentEvent"]:
        """Load apartment events from a JSON file."""
        data = _load_json_list(file_path, "apartment events")
        return [ApartmentEvent(**event) for event in data]
