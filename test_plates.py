import plates

def test_plates_punctuation():
    assert plates.is_valid("A!BH#")==False
    assert plates.is_valid("!#$%")==False

def test_plates_zero_check():
    assert plates.is_valid("AB0")==False

def test_plates_length():
    assert plates.is_valid("A")==False
    assert plates.is_valid("ABCDEFG")==False
    assert plates.is_valid("ABC123")==True

def test_plates_structure():
    assert plates.is_valid("AAA222")==True
    assert plates.is_valid("AA22AA")==False

def test_plates_start():
    assert plates.is_valid("12")==False
    assert plates.is_valid("AB")==True

def test_plates_empty():
    assert plates.is_valid("")==False