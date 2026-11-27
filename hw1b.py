sentence = "this is a rambling sentence that simply goes on and on and on and just simply will not stop that is just the way things are"
words = sentence.split()
wordtocount = {}

for w in words:
    wordtocount[w] = wordtocount.get(w, 0) + 1

print("WORD\tCOUNT")
for word, count in wordtocount.items():
    print(f"{word}\t{count}")

appear_once = 0
appear_twice = 0
appear_thrice = 0
for count in wordtocount.values():
    if count == 1:
        appear_once += 1
    elif count == 2:
        appear_twice += 1
    elif count == 3:
        appear_thrice += 1

print(f"Population Count:\nWords appearing once: {appear_once}\nWords appearing twice: {appear_twice}\nWords appearing thrice: {appear_thrice}")

total_words = len(words)
check_total = appear_once + 2*appear_twice + 3*appear_thrice
print(f"Total words: {total_words}\nCheck Total: {check_total}")
