from count_labels import count_labels

assert count_labels(["anatomy" , "Anatomy" , "Microbiology" , " "]) == {'anatomy' : 2 , 'microbiology':1}
assert count_labels(["Anatomy" , "Microbiology"]) == {'anatomy' : 1 , 'microbiology': 1}
assert count_labels([]) == {}