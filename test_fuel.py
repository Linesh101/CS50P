import fuel

def test_convert():
    assert fuel.convert("3/4")==75
    try:
        fuel.convert("4/3")
        assert False
    except ValueError:
        assert True

    try:
        fuel.convert("4/0")
        assert False
    except ZeroDivisionError:
        assert True

def test_gauge():
    assert fuel.gauge(1)=="E"
    assert fuel.gauge(56)=="56%"
    assert fuel.gauge(99)=="F"