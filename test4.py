
def display_contents():

    my_book = "Glimpse of my beautiful memory"
    contents = {
        "chapter1":  "First memory",
        "chapter2": "fun day",
        "chapter3": "exploring new places",
        "chapter4": "happy moments",
        "chapter5": "cherished friendships",
        "chapter6": "family gatherings"
    }
    print("Book Title: " + my_book)
    print("Contents:")
    for chapter, title in contents.items():
        print(f"{chapter}: {title}")


if __name__ == "__main__":
    display_contents()

    
