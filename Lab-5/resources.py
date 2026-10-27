resources = [
    [101, "Laptop", "Electronics", 8],
    [102, "Projector", "Electronics", 0],
    [103, "Whiteboard", "Classroom", 5],
    [104, "Microphone", "Audio", 3],
    [105, "Camera", "Electronics", 2],
]


# Task 1: Display all resources
def display_resources(resources):
    print("--- All Resources ---")
    for r in resources:
        print("ID:", r[0], "| Name:", r[1], "| Category:", r[2], "| Quantity:", r[3])


# Task 2: Search by category
def search_by_category(resources, category):
    print("\n--- Category:", category, "---")
    for r in resources:
        if r[2].lower() == category.lower():
            print("ID:", r[0], "| Name:", r[1], "| Quantity:", r[3])


# Task 3: Find unavailable resources (quantity == 0)
def find_unavailable(resources):
    print("\n--- Unavailable Resources ---")
    for r in resources:
        if r[3] == 0:
            print("ID:", r[0], "| Name:", r[1], "| Category:", r[2])


# Run the functions
display_resources(resources)
search_by_category(resources, "Electronics")
find_unavailable(resources)
