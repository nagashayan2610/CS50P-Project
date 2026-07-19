from project import calculate_materials, enough_inventory, update_inventory


def test_calculate_materials():
    assert calculate_materials(5, 2, 1, 10) == (50, 20, 10)
    assert calculate_materials(2, 1, 0, 5) == (10, 5, 0)
    assert calculate_materials(20, 8, 2, 1) == (20, 8, 2)


def test_enough_inventory():
    inventory = {
        "Steel": 100,
        "Aluminum": 50,
        "Copper": 20
    }

    assert enough_inventory(inventory, 50, 20, 10) == True
    assert enough_inventory(inventory, 150, 20, 10) == False
    assert enough_inventory(inventory, 50, 60, 10) == False
    assert enough_inventory(inventory, 50, 20, 30) == False


def test_update_inventory():
    inventory = {
        "Steel": 100,
        "Aluminum": 50,
        "Copper": 20
    }

    update_inventory(inventory, 10, 5, 2)

    assert inventory["Steel"] == 90
    assert inventory["Aluminum"] == 45
    assert inventory["Copper"] == 18