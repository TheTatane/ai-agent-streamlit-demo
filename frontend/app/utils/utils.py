from utils.time import epoch_to_hm, get_timestamp


def get_info_message():
    """
    Generates a formatted string with the current time.

    This function retrieves the current timestamp using `get_timestamp()`, converts it to hours and minutes
    using `epoch_to_hm()`, and returns a formatted string indicating the time the message was written.

    Parameters:
    None

    Returns:
    str: A formatted string with the current time in hours and minutes, e.g., "<small> Written at 14:30</small>".
    """
    t = get_timestamp()
    hour_minute_user = epoch_to_hm(t)
    return f"<small> Written at {hour_minute_user}</small>"
