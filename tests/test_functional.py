from src.manager import Manager
from src.models import Parameters
from src.models import Transfer
from src.models import Bill

def test_total_due_pln():
    manager = Manager(Parameters())
    apartment_settlement = manager.get_settlement(
        'apart-polanka',
        2025,
        1
    )
    tenant_settlements = manager.create_tenants_settlements(
        apartment_settlement
    )
    tenants_total_due = sum(
        tenant.total_due_pln
        for tenant in tenant_settlements
    )
    apartment_costs = manager.get_apartment_costs(
        'apart-polanka',
        2025,
        1
    )
    assert tenants_total_due == apartment_costs

def find_apartments_without_bills(self, year, month):
    missing = []

    for apartment in self.apartments:
        has_bill = any(
            bill.apartment == apartment.key
            and bill.settlement_year == year
            and bill.settlement_month == month
            for bill in self.bills
        )

        if not has_bill:
            missing.append(apartment.key)

    return missing

    missing_bills_after = manager.find_apartments_without_bills(
        year=2025,
        month=1
    )

    assert 'apart-polanka' not in missing_bills_after

def test_get_annual_report():
    manager = Manager(Parameters())

    report_2024 = manager.get_annual_report(2024)

    total_costs_2024 = sum(
        bill.amount_pln
        for bill in manager.bills
        if bill.settlement_year == 2024
    )

    total_income_2024 = sum(
        transfer.amount_pln
        for transfer in manager.transfers
        if transfer.settlement_year == 2024
    )

    assert report_2024['year'] == 2024
    assert report_2024['total_costs_pln'] == total_costs_2024
    assert report_2024['total_income_pln'] == total_income_2024
    assert report_2024['balance_pln'] == (
        total_income_2024 - total_costs_2024
    )