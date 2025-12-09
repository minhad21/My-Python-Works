''' first e input nibo text ba number er list
    list jehutu string thakbe oitare list e convert korte hobe
    list er j text ba number likhbo egular modhe koita letter ase,koita digit ase,koita word ase
'''


  

numberofletter = 0
numberofdigit = 0
numberofword = 0
text = input("enter your text = ") # 10 20 30 40     my name is emon
#list = text.split() # split er karone hoye jabe 10,20,30,40 
for x in text:
   x = x.lower()
   if x.isalpha():
      numberofletter = numberofletter+1
   elif x.isdigit():
      numberofdigit = numberofdigit+1
numberofword = len(text.split())
print("number of letter = ",numberofletter)
print("number of digit = ",numberofdigit)
print("number of word = ",numberofword)