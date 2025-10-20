import random
operatorler=['+','*','**','%','/']
operator=random.sample(operatorler,3)
soru=str(random.randint(1,10)),operator[0],str(random.randint(1,10)),operator[1],str(random.randint(1,10))

print(type(soru))
print(soru)

ayirici=""
soru=ayirici.join(soru)
print(soru)

cevap=input('cevabını yaz')

sonuc=eval(soru)
print(soru)

if soru==cevap:
   print('tebrikler')
else:
   print(f'(yanlış {sonuc} cevap)')