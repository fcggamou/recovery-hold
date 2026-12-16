def test_holds():
    from hold.store import holds
    assert holds() == {}
