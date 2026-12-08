from arsenal.retea.scaner import scaneaza


def test_deschis():
    assert scaneaza("example.com", 80)


def test_inchis():
    assert not scaneaza("example.com", 81)
