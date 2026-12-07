"""Run a public, synthetic fixture through the actual Python transformation functions."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
from build import clean, segment, summary  # noqa: E402


def verify_fixture():
    source = Path(__file__).with_name("synthetic_orders.csv")
    items, orders, checks = clean(source)
    rfm, cohort = segment(orders)
    kpis = summary(items, orders, rfm)
    expected = {
        "source_rows": 6,
        "distinct_orders": 5,
        "finished_item_rows": 5,
        "finished_orders": 4,
        "logistics_eligible_orders": 3,
        "finished_net_sales": 290.0,
        "finished_profit": 20.0,
    }
    expected_kpis = {
        "net_sales": 290.0,
        "profit": 20.0,
        "orders": 4,
        "customers": 3,
        "average_order_value": 72.5,
        "late_orders": 1,
        "logistics_orders": 3,
        "late_sales_exposure": 150.0,
        "repeat_customers": 1,
        "repeat_order_sales": 30.0,
        "loss_making_lines": 1,
    }
    for name, value in expected.items():
        assert checks[name] == value, (name, checks[name], value)
    for name, value in expected_kpis.items():
        assert kpis[name] == value, (name, kpis[name], value)
    assert all(v == 0 for v in checks["order_field_conflicts"].values())
    assert sum(orders.item_count) == len(items)
    assert orders.net_sales.sum() == items.net_sales.sum() == 490
    assert len(cohort) > 0 and len(rfm) == 3
    return {"fixture": "synthetic", "status": "PASS", "checks": expected, "kpis": expected_kpis}


if __name__ == "__main__":
    print(json.dumps(verify_fixture(), indent=2))
