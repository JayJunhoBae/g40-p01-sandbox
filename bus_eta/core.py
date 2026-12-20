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


def next_buses(response: dict, now: datetime) -> dict[str, list[int]]:
    """LTA 응답을 {버스 번호: [남은 분, ...]}(빠른 순)으로 바꾼다.

    빈 도착 시각은 뺀다. 도착 정보가 하나도 없는 버스는 결과에서 뺀다.
    """
    result: dict[str, list[int]] = {}
    for service in (response or {}).get("Services") or []:
        minutes = []
        for key in ("NextBus", "NextBus2", "NextBus3"):
            slot = service.get(key) or {}
            m = minutes_until(slot.get("EstimatedArrival", ""), now)
            if m is not None:
                minutes.append(m)
        if minutes:
            result[service["ServiceNo"]] = sorted(minutes)
    return result
