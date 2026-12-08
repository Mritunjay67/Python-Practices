#Mr. Vincent works in a door mat manufacturing company. One day, he designed a new door mat with the following specifications:

#Mat size must be N X M. ( N is an odd natural number, and  M is 3 times N.)
#The design should have 'WELCOME' written in the center.
#The design pattern should only use |, . and - characters.
#Sample Designs

#  Size: 7 x 21 
  #  ---------.|.---------
  #  ------.|..|..|.------
  #  ---.|..|..|..|..|.---
  #  -------WELCOME-------
  #  ---.|..|..|..|..|.---
  #  ------.|..|..|.------
  #  ---------.|.---------

N, M = map(int, input().split())

# Upper part
for i in range(N // 2):
    pattern = ".|." * (2 * i + 1)
    print(pattern.center(M, "-"))

# Middle
print("WELCOME".center(M, "-"))

# Lower part
for i in range(N // 2 - 1, -1, -1):
    pattern = ".|." * (2 * i + 1)
    print(pattern.center(M, "-"))