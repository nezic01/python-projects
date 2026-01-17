# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


#In this project we will do five tasks
#First task is count factorial of random number which we choose.

"""a = int(input("Enter random number"))
x = 1

while a != 0:
    x*=a
    a-=1
print(x)"""

#Second task is to write list of numbers and write the biggest and the smallest number in list
"""numbers = [2, 5, 1, 23, 45]
possible_smallest_number = numbers[0]
length_of_numbers_list = len(numbers)
print(length_of_numbers_list)
counter = 0
while counter < length_of_numbers_list:
    if possible_smallest_number>numbers[counter]:
        possible_smallest_number = numbers[counter]

    counter += 1
print("Smallest number is")
print(possible_smallest_number)"""

#Third task is to write function that check is given word paliondrome

"""""
word = input("Enter word: ")
def check_paliondrome(word):
    counter = 0
    while counter < len(word)// 2:
        if word[counter] != word[-counter-1]:
           print("word is not palindrome")
           break
        counter +=1
    else:print("we have palindrome")

check_paliondrome(word)"""

#Next task is to create dictionaries with student names and grades and calculate their average grade
"""students = {
    "Marko":5.00,
    "Nikola":4.85,
    "Safet":4.76

}
sum = 0
for grade in students.values():
    sum += grade
average = sum/len(students.values())
print(average)"""

#Next task is to check if number is prime
number = int(input("Enter number"))
def checkNumber(number):
 counter = 1
 while (counter <= number):

    if(number%(1+counter)==0 and ((1+counter) != number)):
        print("number is not prime")
        return
    counter +=1
 print("number is prime")
checkNumber(number)


