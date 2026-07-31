# Even or Odd Solution:
# https://www.codewars.com/kata/53da3dbb4a5168369a0000fe
# I used the modulo operator to check if a number has a remainder of zero when divided by 2

def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
    

# Convert a Number to a String:
# https://www.codewars.com/kata/5265326f5fda8eb1160004c8
# str() used to do a type conversion on the numerical input

def number_to_string(num):
    return str(num)


# Remove String Spaces
# https://www.codewars.com/kata/57eae20f5500ad98e50002c5
# Used the .replace string method to find all spaces in the string and replace them with an empty string

def no_space(x):
    return x.replace(" ", "")


# Vowel Count
# https://www.codewars.com/kata/54ff3102c1bad923760001f3
# I used a list of vowels (excluding "y") to check if each character is included in the list as we iterated over the characters ("l") in sentence, if included, we add 1 to count

def get_count(sentence):
    vowels = ["a", "e", "i", "o", "u"]
    count = 0
    for l in sentence:
        if l in vowels:
           count += 1
    return count