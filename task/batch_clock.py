from util import time_service


def capture_offset(local):
    return "0" if local else str(time_service.get_timeoffset())


def worker_clock(offset, local):
    if offset and not local:
        time_service.set_timeoffset(offset)
        time_service.time_source = "batch"
        time_service.last_bili_check = None
    return time_service
