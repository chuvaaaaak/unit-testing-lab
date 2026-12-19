import pytest

from src.inventory import (
    Inventory,
    Item,
    OutOfStockError,
    UnknownItemError,
)


@pytest.fixture
def inventory():
    """Склад с одной позицией: apple, цена 10.0, количество 10."""
    inv = Inventory()
    inv.add(Item("apple", 10.0), quantity=10)
    return inv


@pytest.fixture
def empty_inventory():
    return Inventory()


# ---------- Item ----------

def test_item_valid_data_creates_item():
    item = Item("pear", 2.5, 3)
    assert (item.name, item.price, item.quantity) == ("pear", 2.5, 3)


def test_item_empty_name_raises_value_error():
    with pytest.raises(ValueError, match="name"):
        Item("", 1.0)


def test_item_negative_price_raises_value_error():
    with pytest.raises(ValueError, match="price"):
        Item("x", -0.01)


def test_item_negative_quantity_raises_value_error():
    with pytest.raises(ValueError, match="quantity"):
        Item("x", 1.0, -1)


# ---------- add ----------

def test_add_new_item_creates_position(empty_inventory):
    empty_inventory.add(Item("pear", 2.0), quantity=4)
    assert empty_inventory.find("pear").quantity == 4


def test_add_existing_item_increases_quantity(inventory):
    inventory.add(Item("apple", 10.0), quantity=5)
    assert inventory.find("apple").quantity == 15


def test_add_zero_quantity_raises_value_error(empty_inventory):
    with pytest.raises(ValueError, match="positive"):
        empty_inventory.add(Item("pear", 2.0), quantity=0)


# ---------- remove ----------

def test_remove_partial_quantity_decreases_stock(inventory):
    inventory.remove("apple", 3)
    assert inventory.find("apple").quantity == 7


def test_remove_all_quantity_deletes_item(inventory):
    inventory.remove("apple", 10)
    with pytest.raises(UnknownItemError):
        inventory.find("apple")


def test_remove_unknown_item_raises(inventory):
    with pytest.raises(UnknownItemError):
        inventory.remove("banana")


def test_remove_more_than_stock_raises_out_of_stock(inventory):
    with pytest.raises(OutOfStockError, match="apple"):
        inventory.remove("apple", 11)


def test_remove_zero_quantity_raises_value_error(inventory):
    with pytest.raises(ValueError, match="positive"):
        inventory.remove("apple", 0)


# ---------- find ----------

def test_find_existing_item_returns_item(inventory):
    item = inventory.find("apple")
    assert isinstance(item, Item) and item.name == "apple"


def test_find_unknown_item_raises(inventory):
    with pytest.raises(UnknownItemError):
        inventory.find("banana")


# ---------- total_value ----------

def test_total_value_empty_inventory_is_zero(empty_inventory):
    assert empty_inventory.total_value() == 0


def test_total_value_multiple_items(inventory):
    inventory.add(Item("pear", 2.5), quantity=4)
    assert inventory.total_value() == pytest.approx(110.0)


# ---------- low_stock ----------

def test_low_stock_default_threshold_is_five(empty_inventory):
    empty_inventory.add(Item("a", 1.0), quantity=5)  # на пороге — попадает
    empty_inventory.add(Item("b", 1.0), quantity=6)  # выше порога — нет
    assert empty_inventory.low_stock() == ["a"]


def test_low_stock_explicit_threshold(inventory):
    assert inventory.low_stock(threshold=10) == ["apple"]
    assert inventory.low_stock(threshold=9) == []


def test_low_stock_result_is_sorted(empty_inventory):
    for name in ("cherry", "apple", "banana"):
        empty_inventory.add(Item(name, 1.0), quantity=1)
    assert empty_inventory.low_stock() == ["apple", "banana", "cherry"]


def test_low_stock_negative_threshold_raises_value_error(inventory):
    with pytest.raises(ValueError, match="threshold"):
        inventory.low_stock(threshold=-1)


# ---------- apply_discount ----------

#@pytest.mark.parametrize(
#    "percent, expected",
#    [
#        (0, 100.0),
#        (10, 90.0),
#        (100, 0.0),
#    ],
#)
#def test_apply_discount_valid_percent(inventory, percent, expected):
#    assert inventory.apply_discount(percent) == pytest.approx(expected)


#@pytest.mark.parametrize("percent", [-1, 101])
#def test_apply_discount_invalid_percent_raises_value_error(inventory, percent):
#    with pytest.raises(ValueError, match="percent"):
#        inventory.apply_discount(percent)
