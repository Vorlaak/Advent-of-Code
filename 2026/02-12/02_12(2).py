def get_input() :
    # return("example.txt")
    return("input.txt")

def get_colors(text):
    pos = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    seq = []
    with open(text) as file:
        old_seq = rearrange_seq(list(file.read())[:-1])
        for co in old_seq:
            if co != "\n":
                seq.append(pos[co])
    return seq

def rearrange_seq(seq):
    alphabet = "rvbgyo"
    new_seq = sorted(seq, key=lambda word: [alphabet.index(word)])
    return new_seq

def main() :
    textfile = get_input()
    seq = get_colors(textfile)
    count = 0
    cu = 0
    for co in seq:
        count += (co - cu) % 6
        if (co - cu) == 0:
            count += 6
        cu = co
    print(count)

if __name__=="__main__":
    main()