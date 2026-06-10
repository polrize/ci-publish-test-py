"""Falsification tests for saturating_add_u8."""

from ci_publish_test_py import saturating_add_u8


# Falsification: if the min-clamp were dropped (plain a + b), 255 + 1 == 256 and
# this fails. An import / type check alone can't catch that swap, so the boundary
# test is warranted.
def test_saturates_at_max_instead_of_wrapping() -> None:
    assert saturating_add_u8(255, 1) == 255


# Falsification: a degenerate "always return 255" impl passes the boundary test
# above; ordinary in-range addition must also hold.
def test_adds_normally_within_range() -> None:
    assert saturating_add_u8(2, 3) == 5
