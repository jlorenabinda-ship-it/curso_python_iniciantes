frutas = ["maçã", "banana", "uva"]
print (frutas [0]) #maçã
print (frutas [-1]) #uva
print (frutas [0:2]) #['maçã', 'banana']

frutas.append ("pera")
frutas.insert (1, "kiwi")
frutas.remove ("banana")

print (len (frutas), sorted (frutas))
