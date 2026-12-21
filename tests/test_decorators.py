
from log_processor.decorators.decorators import count_calls


def test_count_calls():
    @count_calls
    def example():
        return "result"

    assert example() == "result"
    assert example() == "result"
    assert example.calls == 2


def test_count_calls_initial_value():
    @count_calls
    def example():
        pass

    assert example.calls == 0
