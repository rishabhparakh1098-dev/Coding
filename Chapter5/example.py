# WAP to return the second largest element from the given list by the user, without using the sort() or sorted() method.
# Example: Input: Enter your list: [56, 43, 77, 29, 47, 21, 63]
# Output: Second Largest: 63

inputlist=eval(input("Enter any list: "))
i=0
for i in inputlist[i]:
    if inputlist[i]==max(inputlist):
        inputlist.pop(i)
        print(max(inputlist))
    i+=1