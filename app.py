from collections import deque


def schedule(jobs):
    queues = deque((key, deque(batch)) for key, batch in jobs.items() if batch)
    result = []
    while queues:
        key, batch = queues.popleft()
        result.append((key, batch.popleft()))
        if batch:
            queues.append((key, batch))
    return result
