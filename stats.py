def get_num_words(text):
    return len(text.split())

def get_char_count(text):
    count = {}
    for char in text.lower():
        if char in count:
            count[char] += 1
        else:
            count[char] = 1
    return count

def sort_on(d):
    return d["num"]

def sort_dict(char_dict):
    #init finishing dict 
    sorted_list = []
    for key in char_dict:
        sorted_list.append({"char": key, "num": char_dict[key]})
    sorted_list.sort(reverse=True, key=sort_on) 
    return sorted_list #sorted list of dicts eg. [{"char": "a", "num": 5037}, {...},... ]
