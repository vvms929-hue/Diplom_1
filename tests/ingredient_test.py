import pytest

from praktikum.ingredient import Ingredient
from tests.data import INGREDIENTS


class TestIngredient:

    @pytest.mark.parametrize("ingredient_type, name, price", INGREDIENTS)
    def test_get_type(self, ingredient_type, name, price):
        assert Ingredient(ingredient_type, name, price).get_type() == ingredient_type

    @pytest.mark.parametrize("ingredient_type, name, price", INGREDIENTS)
    def test_get_name(self, ingredient_type, name, price):
        assert Ingredient(ingredient_type, name, price).get_name() == name

    @pytest.mark.parametrize("ingredient_type, name, price", INGREDIENTS)
    def test_get_price(self, ingredient_type, name, price):
        assert Ingredient(ingredient_type, name, price).get_price() == price
