from tools.greeter import greet
from tools.slugify import slugify


def test_greet():
    assert greet("Ada") == "Hello, Ada!"


def test_slugify():
    assert slugify("Hello, World!") == "hello-world"
