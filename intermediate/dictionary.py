prisonbreak ={
    "name":"Micheal Scofield",
    "brother":"Linkin Burrows",
    "Prison" : {"homie": "Sucre","opp":"T bag"}
}
print(prisonbreak["Prison"]["opp"])
print(prisonbreak.keys())
for key in prisonbreak.keys():
    print (key," : ", prisonbreak[key])
print(prisonbreak.get("name"))
#dictionaries are mutable
prisonbreak["CO"] = "Bradly Bellick"
print(prisonbreak.keys())

#sets eliminates duplicates