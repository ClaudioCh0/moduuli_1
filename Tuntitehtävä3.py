gramma = int(input("Anna grammamäärä: "))
kilogramma = gramma // 1000
jäljelle_jääneet_grammat = gramma % 1000
print(f'{gramma} grammaa on {kilogramma} kilogrammaa ja {jäljelle_jääneet_grammat}grammaa')