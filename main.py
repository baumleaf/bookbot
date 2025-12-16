from stats import (
        count_words,
        count_characters,
        change_dict_to_list,
        sort_on)
import sys

if len(sys.argv) != 2:
    print ("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def get_book_text(file_path):
    with open(file_path) as f:
        files_contents = f.read()
    return files_contents

def main():
    book_text = get_book_text(sys.argv[1])
    num_words = count_words(book_text)
    char_counts = count_characters(book_text)
    char_list = change_dict_to_list(char_counts)
    char_list.sort (reverse = True, key=sort_on)
    print ("============ BOOKBOT ============")
    print (f"Analyzing book found at {sys.argv[1]}")
    print ("----------- Word Count ----------")
    print (f"Found {num_words} total words")
    print ("--------- Character Count -------")
    for item in char_list:
        if not item["char"].isalpha():
            continue
        else: 
            print(f"{item['char']}: {item['num']}") 
    print ("============= END ===============")


main()
