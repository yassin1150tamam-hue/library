the_first_first=[] 
yassin = [] 
#كده احنا عملنا اول شئ وهو انشاء القواءم تاني حاجه وهيه طباعه رساله 
book1=input("please enter the name of a book you own\n ") .lower() 
book2 = input ("enter the name of another book you own (or press 'enter' to skip)\n").lower()  

the_first_first.append(book1) 
the_first_first.append(book2)  
print(f"you library : {the_first_first}")   
#تاني وحاجه وهيه احنا عاوزين نطبع رساله للمستخدم نقول فيه لو بتخيل باي كتابين  
futer= input("enter the name of a book you wish to have in the futuer \n").lower()  
futer1= input("enter the name of another book you wish to have (or press 'enter' to skip)\n").lower()
yassin .append(futer) 
yassin .append(futer1) 
print(F" YOUR WISHLIST : {yassin}")   
#احنا المفرود هنقول لو حصل علي اي واحد منهم ولا لاء 
yasso = input ("enter the name of a book from your wishlist that you have quired (or press 'enter' to skip)\n").lower()  
yassin.remove(yasso) 
the_first_first.append(yasso)  
print(the_first_first)
print(yassin) 
yahoo = input("enter the name of a book from your library you wish to") 
the_first_first.remove(yahoo) 
print(f"final library after donations:{the_first_first}")