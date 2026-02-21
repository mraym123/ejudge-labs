import sys
from datetime import datetime, timedelta, timezone

def parse_datetime(s):
    # Example:
    # 2026-01-01 10:00:00 UTC+03:00
    parts = s.strip().split()

    date_part = parts[0]
    time_part = parts[1]
    tz_part = parts[2]

    y, m, d = map(int, date_part.split('-'))
    hh, mm, ss = map(int, time_part.split(':'))

    sign = 1 if tz_part[3] == '+' else -1
    tz_h = int(tz_part[4:6])
    tz_m = int(tz_part[7:9])

    tz = timezone(sign * timedelta(hours=tz_h, minutes=tz_m))

    return datetime(y, m, d, hh, mm, ss, tzinfo=tz)

def main():
    start = parse_datetime(sys.stdin.readline())
    end = parse_datetime(sys.stdin.readline())

    start_utc = start.astimezone(timezone.utc)
    end_utc = end.astimezone(timezone.utc)

    duration = int((end_utc - start_utc).total_seconds())
    print(duration)

if __name__ == "__main__":
    main()