# text is an immutable string 
text = input().lower()
# convert to manipulate string
list_text = list(text) 

new_alphabet = {
    'a':'@',
    'b':'8',
    'c':'(',
    'd':'|)',
    'e':'3',
    'f':'#',
    'g':'6',
    'h':'[-]',
    'i':'|',
    'j':'_|',
    'k':'|<',
    'l':'1',
    'm':'[]\/[]',
    'n':'[]\[]',
    'o':'0',
    'p':'|D',
    'q':'(,)',
    'r':'|Z',
    's':'$',
    't':"']['",
    'u':'|_|',
    'v':'\/',
    'w':'\/\/',
    'x':'}{',
    'y':'`/',
    'z':'2'
}

# iterate over each char in list
for i in range(len(list_text)):
    if list_text[i] in new_alphabet:
        list_text[i] = new_alphabet[list_text[i]]

new_text = "".join(list_text)
print(new_text)
