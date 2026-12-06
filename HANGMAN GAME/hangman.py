import random as r
import numpy as np
images=[''' 
         
         
         
         ________
              ''',
       '''
                 |
                 |
                 | 
                 |
                 | 
         ________|
       ''',
         '''
          ________
                 |
                 |
                 | 
                 |
                 | 
         ________|
       ''',
            '''
          ________
            |    |
                 |
                 | 
                 |
                 | 
         ________|
       ''',
              '''
          ________
            |    |
            O    |
            |    | 
                 |
                 | 
         ________|
       ''',           '''
          ________
            |    |
            O    |
            |\   | 
                 |
                 | 
         ________|
       ''',
             '''
          ________
            |    |
            O    |
           /|\   | 
                 |
                 | 
         ________|
       ''',
              '''
          ________
            |    |
            O    |
           /|\   | 
             \   |
                 | 
         ________|
       ''',
               '''
          ________
            |    |
            O    |
           /|\   | 
           / \   |
                 | 
         ________|
       ''']
list1=[
['IRONMAN','HULK','CAPTAINAMERICA','THOR','CAPTAINMARVAL','LOKI','VISION','SPIDERMAN','DEADPOOL','FALCON','BLACKWIDOW','HAWKEYE','KANG','DOCTERSTRANGE','WANDA','QUICKSILVER','ANTMAN','BLACKPANTHER','SANCHI','WOLVERINE'],
['THANOS','ULTRON','GREENGOBLIN','VULTURE','REDSKULL','MYSTERIO','HELA','DORMAMMU','ZEMO','DOCTERDOOM','KANG','GRANDMASTER','KAECILIUS','WENWU','GHOST','NAMOR','EGO','KILLMONGER','ZEMO','CASSANDRANOVA'],
['ISMARTSHANKER','BAHUBALI','KGF','AMARAN','PREMALU','HIINANNA','THREE','RAJARANI','JOE','KALKI','PUSHPA','GAMECHANGER','DARLING','HIT','SITARAMAN','ARJUNREDDY','MAHARSHI','JERSEY','HANUMAN','OMBHEEMBUSH'],
['NARUTO','SAKURA','SASUKE','KAKASHI','JIRAYA','TSUNADE','ITACHI','HASHIRAMA','TOBIRAMA','GAARA','PAIN','OBITO','RIN','MADARA','ORACHIMARU','MINATO','SHIKAMARU','NEJI','DEIDARA','ROCKLEE','GUY','TENTEN','KAGUYA','TENTAILS','KIBA','CHOJI','DANZO','SAI','NAGATO','IRUZENSARUTOBI','HINATA','IRUKA','KAKUZU','SHISUI','SASORI'],
['ALLUARJUN','DHANUSH','VIJAYDEVARAKONDA','VIJAYTHALPATHI','PRABHAS','NANI','SURYA','RAMCHARAN','RAVITEJA','NAGARJUNA','CHEERANGIVI','BALAKRISHNA','NTR','SHAHRUKHKHAN','SALMANKHAN','KAMALHASSAN','RANVIRKAPOOR','VENKATESH','MAHESHBABU','SIDDU',]]
print("                                                           HANGMAN\n\n")
print("TOPICS:\n")
print("1.MCU HEROES\n2.MCU VILLANS\n3.TELUGU HEROES\n4.NARUTO CHARACTERS\n5.TELUGU HEROES\n")
a=int(input())
names=r.choice(list1[a-1])
if a<=5:
   find_word=[]
   for i in names:
       find_word.append('_')
   choices=0
   count=1
   ine=1
   while(choices!=8 and count==1):
      print(images[choices])
      if ine==1:
          print(" (Initial)  ====>  ",str(find_word),"\n\n")
          ine=0  
      index=-1
      count=1
      flag1=1
      flag2=0
      alpha=input("Enter(Gauss) an alphabet in capitals :")
      for i in names:
          index+=1
          if i==alpha:
              find_word[index]=alpha
          if i==alpha:
              flag2=1
      if(flag2):
          print("Alphabet is-Matched\n")
      else:
          print("Alphabet is-Mismatched\n")
          choices+=1
      print("\n\n",str(find_word),"\n\n")
      for i in find_word:
          if(chr(95)==i):
              count=1
              break
          else:
             count=0
      if(count==0):
          print("YOU WON THIS MATCH !!!!")
   if(choices==8 ):
       print(images[choices])
       print("\nMan is Hanged....\n")
       print("The Word is:"+names)
else:
    print("Enter the choice correctly:\n")
