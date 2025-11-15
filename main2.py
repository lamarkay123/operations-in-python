#ask the user for an input of tree heights
tree1=float(input("Enter the height of tree 1:"))
tree2=float(input("Enter the height of tree 2:"))
tree3=float(input("Enter the height of tree 3:"))
tree4=float(input("Enter the height of tree 4:"))
tree5=float(input("Enter the height of tree 5:"))
#total height of the trees
total=tree1+tree2+tree3+tree4+tree5
#find the average
avg=total/5
#display the average height
print(f"The average of the trees is:{avg}")
