def count_labels(labels):
    frequency = {}
    for label in labels:
        cleaned = label.strip().lower()
        if not cleaned:
            continue
        if cleaned in frequency:
            frequency[cleaned] +=1 
        else:
            frequency[cleaned] = 1

    return frequency

labels = ["Anatomy" , "anatomy", "Microbiology " , "microbiology" , " "]

print(count_labels(labels))
