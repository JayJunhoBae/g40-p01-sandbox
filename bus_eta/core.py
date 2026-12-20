"""LTA BusArrival 형식의 도착 예정 시각을 다루는 함수들."""
from __future__ import annotations

from datetime import datetime


def minutes_until(estimated_arrival: str, now: datetime) -> int | None:
    """도착 예정 시각(ISO 8601, 시간대 포함)까지 남은 분을 돌려준다.

    값이 비어 있으면(LTA는 다음 버스가 없을 때 빈 문자열을 준다) None.
    이미 지난 시각이면 0. 분은 내림이다.
    """
    if not estimated_arrival:
        return None
    eta = datetime.fromisoformat(estimated_arrival)
    seconds = (eta - now).total_seconds()
    return max(0, int(seconds // 60))
