def saturating_add_u8(a: int, b: int) -> int:
    """Add two u8-range ints, clamping at 255 instead of overflowing."""
    return min(a + b, 255)
