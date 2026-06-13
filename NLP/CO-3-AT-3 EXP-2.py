

subjects = {
    "he": ("singular", "third"),
    "she": ("singular", "third"),
    "it": ("singular", "third"),
    "they": ("plural", "third")
}

verbs = {
    "runs": "singular",
    "writes": "singular",
    "run": "plural",
    "write": "plural"
}

def check_agreement(subject, verb):
    if subject not in subjects or verb not in verbs:
        return False

    return subjects[subject][0] == verbs[verb]

test_cases = [
    ("he", "runs"),
    ("he", "run"),
    ("they", "run"),
    ("they", "writes"),
    ("she", "writes")
]

for s, v in test_cases:
    print(s, v, "->", check_agreement(s, v))
