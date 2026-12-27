def count_labels(labels):
    cleaned = [l.strip() for l in labels if l.strip()]
    lower_label = [label.lower() for label in cleaned]
    frequency = {}
    for label in lower_label:
        if label in frequency:
            frequency[label] +=1 
        else:
            frequency[label] = 1

    return frequency

labels = ["Anatomy" , "anatomy", "Microbiology " , "microbiology" , " "]

print(count_labels(labels))
