def duplicatefind(lst):
    seen= set()
    duplicate = []

    for item in lst:
        if item in seen:
            duplicate.append(item)
        seen.add(item)
    return list(set(duplicate))
    
print(duplicatefind([1,2,3,3,4,3,5]))