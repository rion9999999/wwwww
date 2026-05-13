# ===============================
# 64チーム自動生成コード
# これを teams = {} の代わりに使う
# ===============================

countries = [
    "Japan","Argentina","France","Brazil",
    "England","Spain","Germany","Portugal",
    "Italy","Netherlands","Belgium","Croatia",
    "USA","Mexico","Morocco","Korea",
    "Uruguay","Colombia","Chile","Peru",
    "Denmark","Sweden","Norway","Poland",
    "Turkey","Switzerland","Austria","Serbia",
    "Nigeria","Egypt","Cameroon","Ghana",
    "Canada","Australia","Iran","Saudi",
    "Qatar","China","Thailand","Vietnam",
    "Indonesia","India","Pakistan","Iraq",
    "Ukraine","Greece","Czech","Hungary",
    "Scotland","Wales","Ireland","Finland",
    "Algeria","Tunisia","Senegal","Mali",
    "SouthAfrica","Ecuador","Bolivia","Paraguay",
    "Venezuela","CostaRica","Panama","Jamaica"
]

teams = {}

for c in countries:

    teams[c] = random.randint(70, 99)

# ===============================
# 16グループ自動生成
# ===============================

group_names = [
    "A","B","C","D",
    "E","F","G","H",
    "I","J","K","L",
    "M","N","O","P"
]

groups = {}

index = 0

for g in group_names:

    groups[g] = countries[index:index+4]

    index += 4
