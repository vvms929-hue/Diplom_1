import pytest

from praktikum.bun import Bun
from tests.data import BUNS


class TestBun:

    @pytest.mark.parametrize("name, price", BUNS)
    def test_get_name(self, name, price):
        assert Bun(name, price).get_name() == name

    @pytest.mark.parametrize("name, price", BUNS)
    def test_get_price(self, name, price):
        assert Bun(name, price).get_price() == price
