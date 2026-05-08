def find_duplicates(lst): 
    seen = set() 
    duplicates = [] 
    for item in lst: 
        if item in seen: 
            duplicates.append(item)
        seen.add(item) 
    return list(set(duplicates)) 
        
print(find_duplicates([1,2,3,2,4,3,5])) # Output: [2, 3]