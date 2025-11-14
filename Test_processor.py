import pytest

from order_processor import calculate_discount, update_order_status

# Existing example tests
def test_regular_low_amount():
    assert calculate_discount("regular", 500) == 0

def test_premium_discount():
    assert calculate_discount("premium", 2000) == 200

# Additional tests for full branch coverage

def test_regular_high_amount():
    assert calculate_discount("regular", 1500) == 1500 * 0.05

def test_vip_high_amount():
    assert calculate_discount("vip", 6000) == 6000 * 0.2

def test_vip_low_amount():
    assert calculate_discount("vip", 3000) == 3000 * 0.1

def test_unknown_customer_type():
    with pytest.raises(ValueError):
        calculate_discount("unknown", 500)

def test_update_order_status_pending_paid():
    order = {"status": "pending", "paid": True, "items_available": False}
    assert update_order_status(order) == "processing"

def test_update_order_status_pending_unpaid():
    order = {"status": "pending", "paid": False, "items_available": True}
    assert update_order_status(order) == "awaiting_payment"

def test_update_order_status_processing_items_available():
    order = {"status": "processing", "paid": True, "items_available": True}
    assert update_order_status(order) == "shipped"

def test_update_order_status_processing_items_unavailable():
    order = {"status": "processing", "paid": True, "items_available": False}
    assert update_order_status(order) == "backorder"
