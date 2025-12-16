def count_words(text):
    words = text.split()
    return len(words)

def count_characters(text):
    char_counts = {}
    for char in text:
        char = char.lower()
        if char in char_counts:
            char_counts[char] += 1
        else:
            char_counts[char] = 1
    return char_counts
        
def change_dict_to_list(char_counts):
    count_list = [] 
    for char, count in char_counts.items():
        count_list.append ({
            "char" : char,
            "num" : count
            }
                           )
    return count_list

def sort_on(item):
    return item["num"]

