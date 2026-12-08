from unittest.mock import Mock

import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE
from tests.helpers import make_ingredient_mock


@pytest.fixture
def burger():
    # пустой бургер для каждого теста
    return Burger()


@pytest.fixture
def mock_bun():
    # мок булки: black bun за 100
    bun = Mock(spec=Bun)
    bun.get_name.return_value = "black bun"
    bun.get_price.return_value = 100
    return bun


@pytest.fixture
def mock_sauce():
    # мок соуса: hot sauce за 100
    return make_ingredient_mock(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)


@pytest.fixture
def mock_filling():
    # мок начинки: cutlet за 300
    return make_ingredient_mock(INGREDIENT_TYPE_FILLING, "cutlet", 300)


@pytest.fixture
def burger_with_three_ingredients(burger, mock_sauce, mock_filling):
    # бургер с тремя ингредиентами: соус, начинка, ещё один соус
    burger.add_ingredient(mock_sauce)
    burger.add_ingredient(mock_filling)
    burger.add_ingredient(make_ingredient_mock(INGREDIENT_TYPE_SAUCE, "chili sauce", 300))
    return burger
