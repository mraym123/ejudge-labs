from datetime import datetime, timedelta, timezone
import re
import math

def parse_datetime_with_tz(s):
    date_part, tz_part = s.split(' ')
    dt = datetime.strptime(date_part, "%Y-%m-%d")
    m = re.match(r'UTC([+-])(\d{2}):(\d{2})', tz_part)
    sign = 1 if m[1] == '+' else -1
    hours = int(m[2])
    minutes = int(m[3])
    offset = timedelta(hours=hours, minutes=minutes) * sign
    dt = dt.replace(tzinfo=timezone(offset))
    return dt

# Read input
dt1 = parse_datetime_with_tz(input().strip())
dt2 = parse_datetime_with_tz(input().strip())

# Convert to UTC
utc1 = dt1.astimezone(timezone.utc)
utc2 = dt2.astimezone(timezone.utc)

# Absolute difference in full days
diff_seconds = abs((utc1 - utc2).total_seconds())
full_days = int(diff_seconds // 86400)
print(full_days)