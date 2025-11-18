def sort_by_key(data, key, reverse=False, default_value=float('inf')):

    return sorted(data, key=lambda x: x.get(key, default_value), reverse=reverse)



data = [{'Staff name': 'Grace', 'age': 25}, {'Staff name': 'Hassan', 'age': 30}, {'Staff name': 'Emma'}]

print("Sort by age (ascending):")
print(sort_by_key(data, 'age'))

print("\nSort by age (descending):")
print(sort_by_key(data, 'age', reverse=True))

print("\nSort by name:")
print(sort_by_key(data, 'Staff name'))