profile={
           "name":"Pravalika",
           "date_of_birth":"14-09-2005",
           "age":20,
           "height":5.0,
           "weight":50,
           "is_student" : True
}
skills=["MS office","Tally Prime","Time management","Team work"]
hobbies=["Gardening","Continous learning","Dancing"]
Qualification=("Pursuing MBA","B.com graduate","intermediate")
languages={"English","Telugu","Hindi"}
known_language=list(languages)

print("My name is",profile["name"]+",",
      "my age is",profile["age"],",",
      "my weight  and height is ",profile["weight"],",",profile["height"],",",
      "my hobbies and skills are",hobbies[0],",",hobbies[1],",",hobbies[2],",",skills[0],",",skills[1],",",skills[2],",",skills[3],",",
      "I graduated",Qualification[0],",",Qualification[1],",",Qualification[2],",",
      "languages that know are",known_language[0],",",known_language[1],",",known_language[2],",")
