grammar = {
    "Det": ["the", "a"],
    "N": ["student", "teacher", "book"],
    "V": ["reads", "likes"]
}

def parse_cfg(sentence):
    words = sentence.split()

    if len(words) != 5:
        return "Invalid Sentence"

    if (words[0] in grammar["Det"] and
        words[1] in grammar["N"] and
        words[2] in grammar["V"] and
        words[3] in grammar["Det"] and
        words[4] in grammar["N"]):

        tree = f"""
        S
        ├── NP
        │   ├── Det ({words[0]})
        │   └── N ({words[1]})
        └── VP
            ├── V ({words[2]})
            └── NP
                ├── Det ({words[3]})
                └── N ({words[4]})
        """
        return tree

    return "Invalid Sentence"

tests = [
    "the student reads a book",
    "a teacher likes the book",
    "student reads book",
    "the book likes a teacher",
    "reads the student book"
]

for t in tests:
    print("Input:", t)
    print(parse_cfg(t))
    print()
