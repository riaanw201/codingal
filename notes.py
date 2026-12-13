amount=int(input("please enter the amount for withdraw"))
note1=amount//100
note2=(amount%100)//20
note3=((amount%100)%20)//10
print("the number of 100 dollar bills is",note1)
print("the number of 20 dollar bills is",note2)
print("the number of 10 dollar bills is",note3)