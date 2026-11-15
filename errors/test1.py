dic={"kridha":23,"vanya":34,"pakhi":29, "mannat":25,"vyan":20}
average=23+34+29+25+20
score=average/2
print("The average of all scores is", score)
print("the maximum score is", max(dic))
print("the minimum score is", min(dic))
user=input("Which student score do you want to look up for:")
print(dic.get(user))


