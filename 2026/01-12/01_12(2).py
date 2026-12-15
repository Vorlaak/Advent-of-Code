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
    least_freq_1, least_freq_2, least_freq_3 = 0, 0, 0
    freq_1, freq_2, freq_3 = 0, 0, 0
    for id, freq in freqs.items():
        if freq < freq_1 or freq_1 == 0:
            least_freq_3, least_freq_2, least_freq_1 = least_freq_2, least_freq_1, id
            freq_3, freq_2, freq_1 = freq_2, freq_1, freq
        elif freq < freq_2 or freq_2 == 0:
            least_freq_3, least_freq_2 = least_freq_2, id
            freq_3, freq_2 = freq_2, freq
        elif freq < freq_3 or freq_3 == 0:
            least_freq_3 = id
            freq_3 = freq
    print(int(least_freq_1) * int(least_freq_2) * int(least_freq_3))

if __name__=="__main__":
    main()