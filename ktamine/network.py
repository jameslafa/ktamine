"""Tell whether something is uploading, whatever the program.

Reads the bytes sent on the real network interfaces from /proc/net/dev. The
upload counts as active until it has been below the threshold for a whole
idle timeout, so a pause of a minute doesn't end a long transfer.
"""

import time
from collections import deque
from pathlib import Path

THRESHOLD = 500 * 1000   # bytes/s: an upload at or above this counts as active
WINDOW = 10              # s: the current rate is the average over this long
IDLE_TIMEOUT = 120       # s: no upload for this long means it is over
IGNORED = ("lo", "veth", "docker", "br-", "virbr")  # loopback and local bridges


def sent_bytes():
    """Total bytes transmitted on all real interfaces."""
    total = 0
    try:
        lines = Path("/proc/net/dev").read_text().splitlines()[2:]
    except OSError:
        return 0
    for line in lines:
        name, _, stats = line.partition(":")
        if name.strip().startswith(IGNORED):
            continue
        fields = stats.split()
        if len(fields) >= 9:
            total += int(fields[8])
    return total


class UploadMonitor:
    def __init__(self, threshold=THRESHOLD, window=WINDOW, idle_timeout=IDLE_TIMEOUT):
        self.threshold = threshold
        self.window = window
        self.idle_timeout = idle_timeout
        self.samples = deque()  # (monotonic time, bytes sent)
        self.rate = 0.0         # current bytes/s, as of the last sample
        self.last_upload = time.monotonic()  # last time the rate was above the threshold
        self.sample()           # baseline, so the first real reading has something to compare to

    def sample(self):
        now, sent = time.monotonic(), sent_bytes()
        if self.samples and sent < self.samples[-1][1]:
            self.samples.clear()  # an interface went away; the counters aren't comparable
        self.samples.append((now, sent))
        while len(self.samples) > 2 and now - self.samples[1][0] >= self.window:
            self.samples.popleft()
        (t0, b0), (t1, b1) = self.samples[0], self.samples[-1]
        self.rate = (b1 - b0) / (t1 - t0) if t1 > t0 else 0.0
        if self.rate >= self.threshold:
            self.last_upload = now

    def idle_for(self):
        return time.monotonic() - self.last_upload

    def active(self):
        self.sample()
        return self.idle_for() < self.idle_timeout

    def describe(self):
        self.sample()
        if self.rate >= self.threshold:
            return f"uploading {self.rate / 1000:,.0f} kB/s"
        left = max(0, self.idle_timeout - self.idle_for())
        return f"no upload, ending in {left:.0f} s unless it resumes"
