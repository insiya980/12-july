amount=int(input("Enter the amount:"))
note1=amount//100
note2=(amount%100)//50
note3=((amount%100)%50)//20
note4=(((amount%100)%50)%20)//10
print("the number of 100 notes is",note1)
print("the number of 50 notes is",note2)
print("the number of 20 notes is",note3)
print("the number of 10 notes is",note4)