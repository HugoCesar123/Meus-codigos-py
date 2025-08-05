print("Olá me ajude a testar esse programa")
letra = input("Digite uma letra")
if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u" :
    print("Essa letra que você digitou e uma vogal")
elif letra in "b,c,d,f,g,h,j,k,l,m,n,p,q,r,s,t,v,w,x,y,z":
    print("Essa letra que você digitou e uma consoante")  
else:
    print("Essa letra que você digitou e um símbolo")