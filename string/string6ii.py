# join() upper()
name = 'anbalagan sujanasrishayan'
initials = "".join(([word[0].upper() for word in name.split()]))
print(initials)

dirty_input = "            air   port"
clean = dirty_input.strip()
print(clean)

word_count = "there was a monster living in forest"
wc = len(word_count.split())
print(wc)