#manual code
def sort_dicts_by_key(data, key):
    """Sort list of dicts by key, placing dicts missing the key at the end."""
    # Use tuple so None sorts after valid values
    return sorted(data, key=lambda x: (x.get(key) is None, x.get(key)))
#ai generated code
def sort_dicts(data, key, reverse=False):
    """
    Sort list of dictionaries by a specific key.
    Raises ValueError if key is missing in any dictionary to force data sanity.
    """
    try:
        return sorted(data, key=lambda d: d[key], reverse=reverse)
    except KeyError as e:
        raise ValueError(f"Key '{key}' not found in one or more dictionaries") from e
