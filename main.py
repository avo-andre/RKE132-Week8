from fight import calculate_hit
from read_from_file import read_data


villains = read_data("villains.txt")
hero = read_data("heroes.txt")

hero_weapon = read_data("weapons.txt")
villains_weapon = read_data("weapons.txt")

hero_hit = calculate_hit(hero, hero_weapon)
villains_hit = calculate_hit(villains, villains_weapon)

print(f"{hero} uses {hero_weapon} and hits with power {hero_hit}.")
print(f"{villains} uses {villains_weapon} and hits with power {villains_hit}.")

if hero_hit > villains_hit:
    print(f"{hero} saves the day!")
elif hero_hit < villains_hit:
    print(f"{villains} and the Dark Side wins !")
else:
    print("It's a tie!")