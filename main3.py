#ask the user to enter marks per subject
Biology=float(input("Enter the marks of biology"))
Chemistry=float(input("Enter the marks of chemistry"))
History=float(input("Enter the marks of history"))
french=float(input("Enter the marks of french"))
Physics=float(input("Enter the marks of physics"))
#calculate the total score
total=Chemistry+Biology+History+french+Physics
#avg score
avg=total/5
perc=avg/100 *100
#print the result
print(f"The percentage of the score is:{perc}")