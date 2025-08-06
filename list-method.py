def manage_shopping_list():
    shopping_list = ['milk', 'bread', 'eggs']
    print("shopping list:", shopping_list)
    
    shopping_list.append('cheese')
    print("added 'cheese':", shopping_list)
    
    shopping_list.remove('bread')
    print("removed 'bread':", shopping_list)
    
def find_duplicates(lst):
    seen = set()
    duplicates = set()
    for item in lst:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    return list(duplicates)

def merge_stored_lists(list1, list2):
    return sorted(list1 + list2)

#Analysis

def calculate_statistics(numbers):
    count = len(numbers)
    average = sum(numbers) / count if count > 0 else 0
    minimum = min(numbers)
    maximum = max(numbers)
    range_val = maximum - minimum
    print("statistics:")
    print(f" count: {count}")
    print(f" average: {average:.1f}")
    print(f" min: {minimum}")
    print(f" max: {maximum}")
    print(f" range: {range_val}")
    
def find_outliers(numbers, threshold=1.5):
    
    sorted_nums = sorted(numbers)
    q1 = sorted_nums[len(numbers)//4]
    q3 = sorted_nums[(len(numbers)*3)//4]
    
    iqr = q3 - q1
    
    lower_bound = q1 - threshold * iqr
    upper_bound = q3 + threshold * iqr
    outliers = [n for n in numbers if n < lower_bound or n > upper_bound]
    return outliers

def group_by_category(data):
    grouped = {}
    for item, category in data:
        if category not in grouped:
            grouped[category] = []
        grouped[category].append(item)
    return grouped

def create_numbered_list(items):
    return [f"{i+1}. {item}" for i, item in enumerate(items)]

def zip_data(names, ages):
    return list(zip(names, ages))

def sort_by_multiple_criteria(data):
    return sorted(data, key=lambda x: (x[1], x[0]))

#run examples

print("=== List management ===")
manage_shopping_list()

numbers = [1,2,2,3,4,4,5]
print("\nNumbers:", numbers)
print("duplicates:", find_duplicates(numbers))

list1 = [1, 3, 5]
list2 = [2, 4, 6]

print("\nList1:", list1)
print("List2:", list2)
print("Merged sorted:", merge_stored_lists(list1, list2))

print("\n=== Analysis ===")
grades = [85, 92, 78, 65, 75, 90]
print("Numbers:", grades)
calculate_statistics(grades)