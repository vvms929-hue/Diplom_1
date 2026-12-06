from unittest.mock import Mock

import pytest

from praktikum.bun import Bun
from tests.helpers import make_ingredient_mock


class TestBurger:

    def test_new_burger_has_no_bun(self, burger):
        assert burger.bun is None

    def test_new_burger_has_no_ingredients(self, burger):
        assert burger.ingredients == []

    def test_set_buns_sets_bun(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun is mock_bun

    def test_add_ingredient_adds_to_list(self, burger, mock_sauce):
        burger.add_ingredient(mock_sauce)
        assert burger.ingredients == [mock_sauce]

    def test_add_two_ingredients_keeps_order(self, burger, mock_sauce, mock_filling):
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        assert burger.ingredients == [mock_sauce, mock_filling]

    @pytest.mark.parametrize("index, expected_left", [(0, 1), (1, 0)])
    def test_remove_ingredient_by_index(self, burger, mock_sauce, mock_filling, index, expected_left):
        ingredients = [mock_sauce, mock_filling]
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        burger.remove_ingredient(index)

        assert burger.ingredients == [ingredients[expected_left]]

    @pytest.mark.parametrize(
        "index, new_index, expected_order",
        [
            (0, 2, ["b", "c", "a"]),
            (2, 0, ["c", "a", "b"]),
            (1, 1, ["a", "b", "c"]),
        ],
    )
    def test_move_ingredient(self, burger, index, new_index, expected_order):
        ingredients = {name: make_ingredient_mock("SAUCE", name, 1) for name in ("a", "b", "c")}
        for name in ("a", "b", "c"):
            burger.add_ingredient(ingredients[name])

        burger.move_ingredient(index, new_index)

        assert burger.ingredients == [ingredients[name] for name in expected_order]

    @pytest.mark.parametrize(
        "bun_price, ingredient_prices, expected_price",
        [
            (100, [], 200),
            (100, [50], 250),
            (88.5, [10, 20.5], 207.5),
            (0, [0, 0], 0),
        ],
    )
    def test_get_price(self, burger, bun_price, ingredient_prices, expected_price):
        bun = Mock(spec=Bun)
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)
        for price in ingredient_prices:
            burger.add_ingredient(make_ingredient_mock("FILLING", "any", price))

        assert burger.get_price() == expected_price

    def test_get_price_calls_bun_get_price_once(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        burger.get_price()
        mock_bun.get_price.assert_called_once()

    def test_get_receipt_with_ingredients(self, burger, mock_bun, mock_sauce, mock_filling):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        expected_receipt = (
            "(==== black bun ====)\n"
            "= sauce hot sauce =\n"
            "= filling cutlet =\n"
            "(==== black bun ====)\n"
            "\n"
            "Price: 600"
        )
        assert burger.get_receipt() == expected_receipt

    def test_get_receipt_without_ingredients(self, burger, mock_bun):
        burger.set_buns(mock_bun)

        expected_receipt = (
            "(==== black bun ====)\n"
            "(==== black bun ====)\n"
            "\n"
            "Price: 200"
        )
        assert burger.get_receipt() == expected_receipt
