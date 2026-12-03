from check import check

def test_x():
    res = check("not-a-url")
    assert res["ok"] is False;

def test_y():
    res = check("http://127.0.0.1:1/")
    assert res["ok"] is False;