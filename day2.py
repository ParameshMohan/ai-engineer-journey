dishes=["idli","dosa","puff","briyani"]
print("dishes",dishes)
print(dishes[0])
print(dishes[-1])
print(len(dishes))

dishes.append("vada")
dishes.remove("idli")
dishes[0]="chicken curry"
print(dishes)


# for dish in dishes:
#     print(dish)

# for i in range(5):
#     print(i)


# for i in range(1,6):
#         print(i)

# for number, dish in enumerate(dishes, start =1):
#     print(f"{number}. {dish}")

vehicles = ["bike", "car","scooty","activa"]
for number, vehicle in enumerate(vehicles, start = 10):
    print(f"{number}. {vehicle}")

print(len(vehicles))