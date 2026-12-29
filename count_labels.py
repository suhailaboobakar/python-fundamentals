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

if __name__ == "__main__":
    try: 
        with open("departments.txt", "r", encoding="utf-8") as file:
            content = file.read()
        labels_list = content.splitlines()
        print(count_labels(labels_list))
    except FileNotFoundError:
        print("File not found.")





