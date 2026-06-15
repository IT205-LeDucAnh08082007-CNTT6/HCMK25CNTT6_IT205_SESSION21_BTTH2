import pytest
from btth02 import calculate_total, add_to_order


def test_calculate_total():
    mock_order = [
        {"code": "P1", "quantity": 2},
        {"code": "F1", "quantity": 1}
    ]
    result = calculate_total(mock_order)
    assert result == 125000


def test_invalid_quantity():
    with pytest.raises(ValueError):
        add_to_order("T1", -1)