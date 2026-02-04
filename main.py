#kirjutada programm, mis küsib kasutajalt nime ja tervitab teda nimepidi

#Algus
#Küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#Väljastab tervitust: "Hello, <eesnimi>!"
#Lõpp

first_name = input("Enter your first name:")
print("Hello, " + first_name + "!")

#f-string
print(f"Hello, {first_name}!")


#tehke nii, et programm küsiks kasutajatelt mitte ainult eesnime, vaid ka perekonnanime ning tervitaks eda nime ja perekonnanimega

#Algus
#Küsi kasutajalt eesnime
#Salvesta väärtus muutujasse first_name
#Küsi kasutajalt perekonnanime
#Salvesta väärtus muutujasse last_name
#Väljastab tervitust: "Hello, <eesnimi> <perekonnanimi>!"
#Lõpp
first_name = input("Enter your first name:")
last_name = input("Enter your lastname:")
print("Hello, "+ first_name + last_name + "!")

#f-string
print(f"Hello, {first_name + last_name}!")
