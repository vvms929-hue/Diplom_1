from unittest.mock import Mock

from praktikum.ingredient import Ingredient


def make_ingredient_mock(ingredient_type, name, price):
    # мок ингредиента с нужным типом, названием и ценой
    ingredient = Mock(spec=Ingredient)
    ingredient.get_type.return_value = ingredient_type
    ingredient.get_name.return_value = name
    ingredient.get_price.return_value = price
    return ingredient
