import pytest
from balanced import is_balanced
from Stack import Stack


class TestStack:
    def test_empty(self):
        s = Stack()
        assert s.is_empty() is True
        assert s.size() == 0

    def test_push_peek_size(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.peek() == 2
        assert s.size() == 2
        assert s.is_empty() is False

    def test_pop_lifo(self):
        s = Stack()
        for x in (1, 2, 3):
            s.push(x)
        assert [s.pop() for _ in range(3)] == [3, 2, 1]
        assert s.is_empty() is True

    def test_pop_empty_raises(self):
        with pytest.raises(IndexError):
            Stack().pop()

    def test_peek_empty_raises(self):
        with pytest.raises(IndexError):
            Stack().peek()


@pytest.mark.parametrize("text", [
    "(((([{}]))))",
    "[([])((([[[]]])))]{()}",
    "{{[()]}}",
    "",
    "abc",
])
def test_balanced(text):
    assert is_balanced(text) is True


@pytest.mark.parametrize("text", [
    "}{}",
    "{{[(])]}}",
    "[[{())}]",
    "(",
    ")",
    "([)]",
])
def test_unbalanced(text):
    assert is_balanced(text) is False
