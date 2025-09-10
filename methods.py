
# Methods for manipulating and analyzing data
data = []   # Initialize an empty list to store data
def add_data(item):
    """Add an item to the data list."""
    data.append(item)   
    return data
def remove_data(item):
    """Remove an item from the data list if it exists."""
    if item in data:
        data.remove(item)
    return data
def get_data():
    """Return the current data list."""
    return data
def clear_data():
    """Clear all items from the data list."""
    data.clear()
    return data
def analyze_data():
    """Analyze the data and return basic statistics."""
    if not data:
        return {"count": 0, "mean": None, "min": None, "max": None}
    count = len(data)
    mean = sum(data) / count
    minimum = min(data)
    maximum = max(data)
    return {"count": count, "mean": mean, "min": minimum, "max": maximum}
def filter_data(threshold):
    """Return a list of items greater than the given threshold."""
    return [item for item in data if item > threshold]
print(add_data(10))
print(add_data(20))
print(get_data())
print(analyze_data())
print(filter_data(15))  
print(remove_data(10))
print(get_data())   
print(clear_data())
print(get_data())