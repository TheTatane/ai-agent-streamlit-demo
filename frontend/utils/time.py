import time
from datetime import datetime


def get_timestamp() -> int:
    """Initialise the current Unix timestamp in seconds since the epoch
    Returns:
        float: Current Unix timestamp in seconds with fractional seconds for sub-second precision
    """
    return int(time.time())


def get_hour_and_minute(t: int | float) -> tuple[int, int]:
    """Extract hours and minutes from a timestamp in seconds.

    Args:
        t: Timestamp in seconds since epoch

    Returns:
        Tuple of (hours, minutes) as integers
    """
    # Convert seconds to a time struct
    time_struct = time.localtime(t)
    # Extract hours and minutes
    hours = time_struct.tm_hour
    minutes = time_struct.tm_min
    return hours, minutes


def epoch_to_hm(epoch_time: int | float):
    """Convertit un timestamp Unix en format heures:minutes (HHh MMm).

    Args:
        epoch_time (int): Timestamp Unix (en secondes) à convertir.
            Peut être un entier ou une chaîne de caractères représentant un nombre.

    Returns:
        str: Chaîne au format "HHh MMm" (ex: "14h 30m").

    Raises:
        ValueError: Si le timestamp est invalide ou hors plage.
        OSError: Si la conversion échoue (ex: timestamp trop ancien/futur).

    Example:
        >>> epoch_to_hm(1765119715)
        '14h 30m'  # Exemple hypothétique (résultat réel dépend du timestamp)
    """
    dt = datetime.fromtimestamp(epoch_time)
    return dt.strftime("%Hh%M")
