from stats import get_num_words, get_char_count, sort_dict
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        book = f.read()
        return book

def main():
    
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    file_text = get_book_text(sys.argv[1])
    num_words = get_num_words(file_text)
    char_count = get_char_count(file_text)
    sorted_report = sort_dict(char_count)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for value in sorted_report:
        if not value["char"].isalpha():
            continue
        print(f"{value['char']}: {value['num']}")
    print("============= END ===============")
    
main()
