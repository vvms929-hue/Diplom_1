import pytest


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

    @pytest.mark.parametrize("index", [0, 1, 2])
    def test_remove_ingredient_by_index(self, burger_with_three_ingredients, index):
        removed_ingredient = burger_with_three_ingredients.ingredients[index]

        burger_with_three_ingredients.remove_ingredient(index)

        assert removed_ingredient not in burger_with_three_ingredients.ingredients

    def test_remove_ingredient_decreases_count(self, burger_with_three_ingredients):
        burger_with_three_ingredients.remove_ingredient(0)

        assert len(burger_with_three_ingredients.ingredients) == 2

    @pytest.mark.parametrize("index, new_index", [(0, 2), (2, 0), (1, 0)])
    def test_move_ingredient_puts_it_to_new_index(self, burger_with_three_ingredients, index, new_index):
        moved_ingredient = burger_with_three_ingredients.ingredients[index]

        burger_with_three_ingredients.move_ingredient(index, new_index)

        assert burger_with_three_ingredients.ingredients[new_index] is moved_ingredient

    def test_move_ingredient_keeps_ingredients_count(self, burger_with_three_ingredients):
        burger_with_three_ingredients.move_ingredient(0, 2)

        assert len(burger_with_three_ingredients.ingredients) == 3

    @pytest.mark.parametrize(
        "bun_price, sauce_price, filling_price, expected_price",
        [
            (100, 100, 300, 600),
            (88.5, 10, 20.5, 207.5),
            (0, 0, 0, 0),
        ],
    )
    def test_get_price_with_ingredients(
        self, burger, mock_bun, mock_sauce, mock_filling, bun_price, sauce_price, filling_price, expected_price
    ):
        mock_bun.get_price.return_value = bun_price
        mock_sauce.get_price.return_value = sauce_price
        mock_filling.get_price.return_value = filling_price
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        assert burger.get_price() == expected_price

    def test_get_price_without_ingredients(self, burger, mock_bun):
        burger.set_buns(mock_bun)

        assert burger.get_price() == 200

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
