import pytest

from calculations import peak_point, queue_rate, queue_size, traffic_status, validate_time


def test_queue_size_at_start():
    assert queue_size(0) == pytest.approx(8)


def test_queue_size_at_peak():
    assert queue_size(4) == pytest.approx(32)


def test_derivative_at_peak_is_zero():
    assert queue_rate(4) == pytest.approx(0)


def test_peak_point():
    assert peak_point() == pytest.approx((4, 32))


def test_status_changes_around_peak():
    assert traffic_status(2) == "Increasing"
    assert traffic_status(4) == "Near peak"
    assert traffic_status(5.5) == "Decreasing"


@pytest.mark.parametrize("bad_time", [-0.1, 6.1, float("nan"), float("inf")])
def test_invalid_time_is_rejected(bad_time):
    with pytest.raises(ValueError):
        validate_time(bad_time)
