from fontTools.colorLib.geometry import Circle


def test_inside_default_tolerance_keeps_near_miss():
    # The default relative tolerance is unchanged, so the existing radial
    # gradient containment decisions keep working as before.
    assert Circle((0, 0), 10.0005).inside(Circle((0, 0), 10))


def test_inside_strict_tolerance_rejects_near_miss():
    assert not Circle((0, 0), 10.0005).inside(Circle((0, 0), 10), tolerance=0)


def test_inside_requested_tolerance_accepts_near_miss():
    assert Circle((0, 0), 10.05).inside(Circle((0, 0), 10), tolerance=0.01)


def test_inside_always_accepts_strictly_contained_circle():
    assert Circle((0, 0), 9).inside(Circle((0, 0), 10), tolerance=0)
