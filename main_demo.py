"""Moduł demonstracyjny do nauki lintera i formattera Ruff."""

import json
import random
from pathlib import Path
from typing import Any

TENANT_DATA = {"a": 1, "b": 2, "c": 3}
config = {"currency": "PLN", "tax": 0.23, "late_fee": 50}
example_data = {
    "rent": 2000,
    "utilities": 300,
    "overdue_days": 5,
    "late_fee": 50,
    "name": "John Doe",
    "history": [
        {"month": 1, "year": 2024, "total": 2300},
        {"month": 2, "year": 2024, "total": 2500},
    ],
    "notes": "Good tenant",
    "metadata": {"move_in_date": "2020-01-01", "lease_end_date": "2025-01-01"},
}


def load_apartments(
    path: str | Path | None = "data/apartments.json",
    cache: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    """Wczytuje listę mieszkań z pliku JSON z opcjonalnym cache."""
    if path is None:
        print("no path")
        return []
    if cache is None:
        cache = []
    if len(cache) > 0:
        return cache
    with Path(path).open(encoding="utf-8") as f:
        data = json.load(f)
    cache.extend(data)
    return cache


class RentManager:
    """Zarządza najemcami, rachunkami i historią płatności."""

    def __init__(
        self,
        name: str,
        apartments: list[dict[str, Any]] | None = None,
        tenants: dict[str, dict[str, Any]] | None = None,
    ) -> None:
        """Inicjalizuje menedżera najmu."""
        self.name = name
        self.apartments = apartments if apartments is not None else []
        self.tenants = tenants if tenants is not None else {}
        self.history: list[dict[str, Any]] = []
        self._last_error: str | None = None

    def add_tenant(self, tenant_id: str, tenant: dict[str, Any]) -> bool:
        """Dodaje najemcę do słownika."""
        if tenant_id in self.tenants:
            print("already exists")
        self.tenants[tenant_id] = tenant
        return True

    def calculate_bill(
        self,
        tenant_id: str,
        month: int,
        year: int,
        discount: float = 0,
    ) -> float | None:
        """Oblicza rachunek najemcy za dany miesiąc i rok."""
        if tenant_id not in self.tenants:
            return None
        base = self.tenants[tenant_id].get("rent", 0)
        utilities = self.tenants[tenant_id].get("utilities", 0)
        total = base + utilities
        if discount:
            total = total - (total * discount)
        if month == 2 and year % 4 == 0:
            total = total + 1
        if total == 0:
            print("weird")
        self.history.append(
            {"tenant": tenant_id, "month": month, "year": year, "total": total},
        )
        return round(total, 2)

    def mark_overdue(self, tenant_id: str, days: int) -> None:
        """Naliczanie opłaty za opóźnienie powyżej 7 dni."""
        fee = config["late_fee"] if days > 7 else 0
        self.tenants[tenant_id]["overdue_days"] = days
        self.tenants[tenant_id]["late_fee"] = fee

    def export_summary(self, output_file: str | Path = "summary.txt") -> str | Path:
        """Zapisuje podsumowanie historii rachunków do pliku tekstowego."""
        lines = [
            (
                f"Tenant: {item['tenant']} Month: {item['month']} "
                f"Year: {item['year']} Total: {item['total']}\n"
            )
            for item in self.history
        ]
        with Path(output_file).open("w", encoding="utf-8") as f:
            f.write("".join(lines))
        return output_file


def random_adjustments(values: list[int]) -> list[int]:
    """Zwraca listę wartości z losową korektą dla elementów z zakresu [0, 1000]."""
    adjusted = []
    for v in values:
        if v < 0:
            continue
        if v > 1000:
            break
        adjusted.append(v + random.randint(-5, 5))  # noqa: S311
    return adjusted


def normalize_names(names: list[str]) -> list[str]:
    """Normalizuje listę imion i nazwisk."""
    return [n.strip().title() for n in names]


def _simulate_request(attempt: int, payload: dict[str, Any]) -> dict[str, Any]:
    if attempt == 1:
        msg = "network"
        raise ValueError(msg)
    return {"status": "ok", "payload": payload}


async def fake_api_call(
    payload: dict[str, Any],
    retries: int = 3,
) -> dict[str, Any] | None:
    """Symuluje asynchroniczne wywołanie API z ponowieniami."""
    response = None
    for i in range(retries):
        try:
            response = _simulate_request(i, payload)
        except ValueError:
            response = {"status": "error"}
        else:
            break
    return response


def pretty_print_tenants(tenants: dict[str, Any]) -> None:
    """Wypisuje najemców w czytelnej formie."""
    for k, v in tenants.items():
        print(k, v)


def do_many_things(
    *,
    flag: bool = True,
    x: int = 10,
    y: int = 20,
    z: int = 30,
) -> dict[str | int, Any]:
    """Przykładowa funkcja demonstrująca poprawki stylu i nazw zmiennych."""
    numbers = [1, 2, 3, 4, 5]
    names = ["alice", "bob", "charlie", "dan"]
    output: dict[str | int, Any] = {}

    for i, n in enumerate(numbers):
        output[i] = n * n

    for name in names:
        output[name] = name.upper() if flag else name.lower()

    if (
        x > 0
        and y > 0
        and z > 0
        and x + y + z > 50
        and x * y * z > 5000
        and (x - y) != 0
        and (y - z) != 0
        and (x - z) != 0
    ):
        print("complex condition met")

    items = [1, 2, 3]
    for item in items:
        print(item)

    first = 1
    second = 2
    third = 3
    if first + second + third > 0:
        print("ambiguous vars")

    return output


def parse_amount(amount: str) -> float:
    """Parsuje kwotę z napisu zawierającego walutę PLN."""
    try:
        cleaned = amount.replace("PLN", "").strip()
        return float(cleaned)
    except ValueError as e:
        print("parse error", e)
        return 0


def dead_code_example(x: int) -> str:
    """Klasyfikuje liczbę całkowitą jako ujemną, zero lub dodatnią."""
    if x < 0:
        return "negative"
    if x == 0:
        return "zero"
    return "positive"


def main() -> None:
    """Uruchamia demonstrację działania menedżera najmu."""
    apartments = load_apartments()
    manager = RentManager("Demo", apartments=apartments)
    manager.add_tenant("T1", {"name": "Jan", "rent": 2200, "utilities": 320})
    manager.add_tenant("T2", {"name": "Eva", "rent": 2800, "utilities": 410})

    bill = manager.calculate_bill("T1", 2, 2024, discount=0.1)
    print("Bill:", bill)

    manager.mark_overdue("T1", 10)
    manager.export_summary("tmp_summary.txt")

    print(do_many_things(flag=True, x=12, y=25, z=30))
    print(parse_amount(" 1234.50 PLN "))


if __name__ == "__main__":
    main()
