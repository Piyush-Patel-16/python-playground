words = ['apple', 'banana', 'cherry', 'date', 'elderberry']

gen_of_len_of_words = (x[0] for x in words if len(x) > 5)
list_of_len_of_word_greater_than_5 = list(gen_of_len_of_words)

print(list_of_len_of_word_greater_than_5)