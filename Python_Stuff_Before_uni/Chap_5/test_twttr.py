# import sys
# import os

# target_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'twttr'))

# sys.path.insert(0, target_dir)


from Chap_2.twttr import shorten

def test_shorten():
    assert shorten("twitter") == "twttr"
    assert shorten("Hello World") == "Hll Wrld"
    assert shorten("AEIOUaeiou") == ""
    assert shorten("Python Programming") == "Pythn Prgrmmng"
    assert shorten("") == ""