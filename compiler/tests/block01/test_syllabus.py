"""Block 1 tests from the 10-411 syllabus examples.

The only interface they rely on:
    parse(text) -> dict[name, UOp]
    run(text)   -> dict[name, value], raises AssertionError on a failing assert
"""
import pytest
from z2k import parse, run


def test_syllabus_add_then_assert():
    run("%sum = add 2 3\n%test = assert %sum 5")


def test_failing_assert_raises():
    with pytest.raises(AssertionError):
        run("%sum = add 2 3\n%test = assert %sum 6")


def test_value_is_folded():
    assert run("%sum = add 2 3")["sum"] == 5


def test_chain_reaches_fixpoint():
    assert run("%a = add 1 2\n%b = add %a 4")["b"] == 7


def test_same_expression_is_same_object():
    g = parse("%a = add 2 3\n%b = add 2 3")
    assert g["a"] is g["b"]
