words = ['hello', 'hi', 'world']

gen_len = (len(i) for i in words )
print(gen_len)

lenght_of_words = list(gen_len)

print(lenght_of_words)