from bank import value

def test_value_Hello():
    assert value("Hello")==0
    assert value("hello")==0
def test_value_H():
    assert value("h")==20
    assert value("H")==20
    assert value("hi")==20
    assert value("HI")==20

def test_value_no_H():
    assert value("bye")==100
    assert value ("goodbye")==100    