from unittest.mock import Mock

import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE
from tests.helpers import make_ingredient_mock


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def mock_bun():
    bun = Mock(spec=Bun)
    bun.get_name.return_value = "black bun"
    bun.get_price.return_value = 100
    return bun


@pytest.fixture
def mock_sauce():
    return make_ingredient_mock(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)


@pytest.fixture
def mock_filling():
    return make_ingredient_mock(INGREDIENT_TYPE_FILLING, "cutlet", 300)
