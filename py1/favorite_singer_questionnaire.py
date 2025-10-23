#favorite_singer_questionnaire.py

i = 0
while i <= 6:
    answer = input("Who is your favorite singer? :")
    with open("favorite_singer.txt","w")as f:
        f.write(answer)
    i += 1
