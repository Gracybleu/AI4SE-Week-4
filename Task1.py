# Sort list of dicts by key
def sort_list_of_dicts(items, key, reverse=False, missing='last', case_insensitive=False):
    """
    Return a new list of dicts sorted by dict[key].

    Params:
      - items: iterable of dict
      - key: key to sort by
      - reverse: sort descending when True
      - missing: 'first' or 'last' (where dicts missing the key appear)
      - case_insensitive: lower-case strings before comparing

    Examples:
      sort_list_of_dicts([{'a':2},{}, {'a':1}], 'a') -> [{'a':1},{'a':2}, {}]  # missing last
    """
    if missing not in ('first', 'last'):
        raise ValueError("missing must be 'first' or 'last'")

    def _norm(v):
        if case_insensitive and isinstance(v, str):
            return v.lower()
        return v

    if missing == 'first':
        missing_flag_present, missing_flag_absent = 1, 0
    else:
        missing_flag_present, missing_flag_absent = 0, 1

    def _keyfn(d):
        if key in d:
            return (missing_flag_present, _norm(d[key]))
        return (missing_flag_absent, None)

    return sorted(list(items), key=_keyfn, reverse=reverse)

# Simple demo when run as script
if __name__ == "__main__":
    data = [{'name': 'Bob', 'age': 30}, {'name': 'alice', 'age': 25}, {}, {'name': 'Charlie'}]
    print("sort by age:", sort_list_of_dicts(data, 'age'))
    print("sort by name, case-insensitive:", sort_list_of_dicts(data, 'name', case_insensitive=True))