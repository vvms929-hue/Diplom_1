import pytest

from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


class TestDatabase:

    def test_available_buns_returns_three_buns(self):
        assert len(Database().available_buns()) == 3

    @pytest.mark.parametrize("index, name", [(0, "black bun"), (1, "white bun"), (2, "red bun")])
    def test_available_bun_name(self, index, name):
        assert Database().available_buns()[index].get_name() == name

    @pytest.mark.parametrize("index, price", [(0, 100), (1, 200), (2, 300)])
    def test_available_bun_price(self, index, price):
        assert Database().available_buns()[index].get_price() == price

    def test_available_ingredients_returns_six_ingredients(self):
        assert len(Database().available_ingredients()) == 6

    @pytest.mark.parametrize(
        "index, ingredient_type",
        [(0, INGREDIENT_TYPE_SAUCE), (2, INGREDIENT_TYPE_SAUCE), (3, INGREDIENT_TYPE_FILLING), (5, INGREDIENT_TYPE_FILLING)],
    )
    def test_available_ingredient_type(self, index, ingredient_type):
        assert Database().available_ingredients()[index].get_type() == ingredient_type

    @pytest.mark.parametrize("index, name", [(0, "hot sauce"), (2, "chili sauce"), (3, "cutlet"), (5, "sausage")])
    def test_available_ingredient_name(self, index, name):
        assert Database().available_ingredients()[index].get_name() == name

    @pytest.mark.parametrize("index, price", [(0, 100), (2, 300), (3, 100), (5, 300)])
    def test_available_ingredient_price(self, index, price):
        assert Database().available_ingredients()[index].get_price() == price
