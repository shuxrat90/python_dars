# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 08:41:19 2026

@author: ANVAR
"""

# x = 10
# print(type(x))
# matn = "salom"
# print(type(matn))
# print(matn.upper())
# print(x.upper())

# def salom():
#     print("Assalomu alaykum")
    
# print(type(salom))    

# class Talaba:
#     def __init__(self,ism,familiya,tyil):
#         self.ism = ism
#         self.familiya = familiya
#         self.tyil = tyil
#     def get_name(self):
#         return self.ism 
    
#     def get_lastname(self):
#         return self.familiya

#     def get_age(self,yil):
#         return yil - self.tyil            
        
#     def tanishtir(self):
#         return(f"Ismim {self.ism} {self.familiya}, tug'ilgan yilim {self.tyil}")
        
        
     
        
# talaba1 = Talaba("Olim","Olimov",2000)        
# talaba2 = Talaba("Hasan","Husanov",1995)          
# talaba3 = Talaba("Akrom","Alimov",2004)      


# class Talaba:
#     """Talaba nomli klass yaratamiz"""
#     def __init__(self,ism,familiya,tyil):
#         """Talabaning xususiyatlari"""
#         self.ism = ism
#         self.familiya = familiya
#         self.tyil = tyil
    
#     def get_name(self):
#         """Talabaning ismini qaytaradi"""
#         return self.ism
    
#     def get_lastname(self):
#         """Talabaning familiyasini qaytaradi"""
#         return self.familiya
    
#     def get_fullname(self):
#         """Talabaning ism-familiyasini qaytaradi"""
#         return f"{self.ism} {self.familiya}"
    
#     def get_age(self,yil):
#         """Talabaning yoshini qaytaradi"""
#         return yil-self.tyil
    
#     def tanishtir(self):
#         print(f"Ismim {self.ism} {self.familiya}. {self.tyil} yilda tu'gilganman")
        
        
# talaba1 = Talaba("Alijon","Valiyev",2000)
# print(talaba1.get_fullname())

# talaba1 = Talaba("Alijon","Valiyev",2000)
# print(talaba1.get_age(2021))


# class User:
#     def __int__(self,name,username,email):
#         self.name = name
#         self.uname = username
#         self.mail = email
    
#     def describe():
#         pass
    
#     def get_email():
#         pass
    
    
# AMALIYOT
# Web sahifangiz uchun foydalanuvchi (user) klassini tuzing. Klassning xususiyatlari
 # sifatida odatda ijtimoiy tarmoqlar talab qiladigan ma'lumotlarni kiriting 
 # (ism, foydalanuvchi ismi, email, va hokazo)    


# class User:
#     def __init__(self,ism,fism,email,tyil):
#         self.ism = ism
#         self.fism = fism
#         self.email = email
#         self.tyil = tyil
    
#     def get_info(self):
#         return(f"Foydalanuvchi: {self.ism}{self.tyil}")     
    
#     def get_fism(self):
#         return(f"ismi: {self.fism}") 
    
#     def get_email(self):
#         return(f"email: {self.email}")         
    
# foydalanuvchi1 = User("shuxrat", "Shuhratjon", "shuhrat@mail.ru", 1990)  
# foydalanuvchi2 = User("farhod", "Farhodjon", "farhod@mail.ru", 1985)
# foydalanuvchi3 = User("nasim", "Nasimjon", "nasim@mail.ru", 1956)


# Klassga bir nechta metodlar qo'shing, jumladan get_info() metodi foydalanuvchi 
# haqida yig'ilgan ma'lumotlarni chiroyli qilib chiqarsin (masalan:
# "Foydalanuvchi: alijon1994, ismi: Alijon Valiyev, email: alijon1994@gmail.com)    


# Klassdan bir nechta obyektlar yarating va uning xususiyatlari va metodlariga 
# murojat qiling.      
        
        
class Talaba:
    """Talaba nomli klass yaratamiz"""

    def __init__(self, ism, familiya, tyil):
        """Talabaning xususiyatlari"""
        self.ism = ism
        self.familiya = familiya
        self.tyil = tyil

    def tanishtir(self):
        print(f"Ismim {self.ism} {self.familiya}. {self.tyil} yilda tu'gilganman")


talaba1 = Talaba("Alijon", "Valiyev", 2000)
print(talaba1.ism)
print(talaba1.familiya)
talaba1.tanishtir()

talaba2 = Talaba("Olim", "Olimov", 1995)
talaba2.tanishtir()
talaba3 = Talaba("Husan", "Akbarov", 2004)
talaba4 = Talaba("Hasan", "Akbarov", 2004)
talaba4.tanishtir()