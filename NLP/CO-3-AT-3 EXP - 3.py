np_prob = {
    "John": 0.6,
    "Mary": 0.4
}

vp_prob = {
    "runs": 0.5,
    "walks": 0.5
}

def sentence_probability(sentence):
    words = sentence.split()

    if len(words) != 2:
        return 0.0

    np = words[0]
    vp = words[1]

    if np not in np_prob or vp not in vp_prob:
        return 0.0

    return 1.0 * np_prob[np] * vp_prob[vp]


tests = [
    "John runs",
    "John walks",
    "Mary runs",
    "Mary walks",
    "Peter runs"
]

for t in tests:
    print(t, "->", sentence_probability(t))
