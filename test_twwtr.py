import twttr

def test_twwtr():
    assert twttr.shorten("hello")=="hll"
    assert twttr.shorten("HELLO")=="HLL"
    assert twttr.shorten("HelLO")=="HlL"
    assert twttr.shorten("hll")=="hll"
    assert twttr.shorten("eo")==""
    assert twttr.shorten("hello156")=="hll156"
    assert twttr.shorten("hello!")=="hll!"