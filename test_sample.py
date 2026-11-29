import pytest
from sample import *


import pytest

def test_add_normal():
    assert add(1, 2) == 3

def test_add_limit():
    assert add(10**20, 1) == 10**20 + 1
 
import pytest

def test_divide_normal():
    assert divide(10, 2) == 5

def test_divide_zero():
    with pytest.raises(ValueError):
        divide(10, 0)