def get_input() :
    # return("example.txt")
    return("input.txt")

def get_freqs(text):
    freqs = {}
    with open(text) as file:
        for line in file:
            line = line[:-1]
            num = freqs.get(line, 0)
            num += 1
            freqs[line] = num
    return freqs

def main():
    textfile = get_input()
    freqs = get_freqs(textfile)
    most_freq_1, most_freq_2, most_freq_3 = 0, 0, 0
    freq_1, freq_2, freq_3 = 0, 0, 0
    for id, freq in freqs.items():
        if freq > freq_1:
            most_freq_3, most_freq_2, most_freq_1 = most_freq_2, most_freq_1, id
            freq_3, freq_2, freq_1 = freq_2, freq_1, freq
        elif freq > freq_2:
            most_freq_3, most_freq_2 = most_freq_2, id
            freq_3, freq_2 = freq_2, freq
        elif freq > freq_3:
            most_freq_3 = id
            freq_3 = freq
    print(int(most_freq_1) * int(most_freq_2) * int(most_freq_3))

if __name__=="__main__":
    main()