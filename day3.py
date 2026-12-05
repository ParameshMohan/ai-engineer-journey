# person = {
#     "name":"Paramesh",
#     "age":30,
#     "city":"Manama"
# }
# print(person)

# print(person["name"])
# # print(person.get("city"))
# print(person["city"])
# print (person.get("salary"))
# print (person.get("salaray",0))

# person["age"]= 31
# person["job"] = "developer"
# del person["city"]
# print(person)

# for key, value in person.items():
#     print(f"{key} {value}")

# print(person.keys())
# print(person.values())
# print("age" in person)

# List of dictionaries
messages=[
    {"role":"user","content":"Hi"},
    {"role":"assistant","content":"Hello! how can I help you "}
]
for msg in messages:
    print(f"{msg["role"]} : {msg["content"]}")

    person1 ={
        'name':"Paramesh",
'age':30,
'city':"Manama",
'job':"Developer"
    }

print("init",person1)
person1['city'] ="Dubai"
# print(person1)
person1["salary"]=300
for key,value in person1.items():
    print(f"{key}: {value}")