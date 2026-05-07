# TODO: Update the main function to your needs or remove it.
import time
import random
def main() -> None:
    game1=Game()
    game1.game()
class Starship():
  def __init__(self,name ,ship_type):
    self.name=name
    self.ship_type=ship_type
    if self.ship_type=="Starfighter":
        self.recharge_cost=0.5
        self.damage_cost=0.5
        self.max_damage=30
        self.original_strength=50
        self.energy=200
        self.shield_strength=50
    elif self.ship_type=="Shuttle":
        self.recharge_cost=1
        self.damage_cost=0.5
        self.max_damage=45
        self.original_strength=100
        self.energy=100
        self.shield_strength=100
    elif self.ship_type=="Stardestroyer":
        self.recharge_cost=1.5
        self.damage_cost=0.3
        self.max_damage=60
        self.original_strength=200
        self.energy=75
        self.shield_strength=200    
        
  def change_energy(self,changeamount ):
        self.energy+=changeamount
        if self.energy<=0:
             print("The crew of the "+self.name+" has died!")
             time.sleep(20)
             Game.end()  
  def change_shield(self,changeamounts ):
        self.shield_strength+=changeamounts
        if self.shield_strength<=0:  
            print("The crew of the "+self.name+" has died!")
            time.sleep(20)
            Game.end()            
  def return_status(self):
    print("The ship called the "+self.name+" has "+str(self.energy)+" energy left and "+str(self.shield_strength)+" shield strength. ")
  def attack(self,target,damage,loss):
    print("The "+self.name+" has attacked the "+target.name+"  ")
    target.change_shield(-damage)
    self.change_energy(-(loss*damage))
    if target.shield_strength<=0:
        print("The crew of the "+target.name+" has died!")
        time.sleep(20)
        Game.end()
    if self.energy<=0:
        print("The crew of the "+self.name+" has died!")
        time.sleep(20)
        Game.end()    
    
  def recharge(self,amount,loss):
    print("The "+self.name+" is recharging ")
    if int(amount)+self.shield_strength<=self.original_strength:
      self.change_shield(int(amount))
      self.change_energy(-(loss*int(amount)))
    else:
      print("Enter a smaller amount. The ship can not hold that much strength")
class Game():
    def _init_(self):
        self.shipone=None
        self.shiptwo=None

    def create_ships(self):
        name1=input("In this game, you will make starships and battle you're opponent. Player 1, enter the name of your ship ")
        print("")
        ship1=input("Now that you have entered your name, what type of ship would you like? Say Starfighter for an agile ship that have a weak shield easy to recharge and a medium attack, Stardestroyer for a strong shield and attack very hard to recharge, or Shuttle for a ship medium in each category  ")
        print("")
        name2=input("Enter your ship's name, Player 2 ")
        print("")
        ship2=input("What type of ship would you like, Player 2? ")
        if ship1=="Starfighter":
            self.shipone=Starship(name1,"Starfighter")
        elif ship1=="Shuttle":
            self.shipone=Starship(name1,"Shuttle")
        elif ship1=="Stardestroyer":
            self.shipone=Starship(name1,"Stardestroyer")
        if ship2=="Starfighter":
            self.shiptwo=Starship(name2,"Starfighter")
        elif ship2=="Shuttle":
            self.shiptwo=Starship(name2,"Shuttle")
        elif ship2=="Stardestroyer":
            self.shiptwo=Starship(name2,"Stardestroyer")
        ship1=self.shipone.ship_type
        ship2=self.shiptwo.ship_type
    def create_ship(self):
        name1=input("In this game, you will make starships and battle you're opponent. Player 1, enter the name of your ship ")
        print("")
        ship1=input("Now that you have entered your name, what type of ship would you like? Say Starfighter for an agile ship that have a weak shield easy to recharge and a medium attack, Stardestroyer for a strong shield and attack very hard to recharge, or Shuttle for a ship medium in each category  ")
        print("")
        if ship1=="Starfighter":
            self.shipone=Starship(name1,"Starfighter")
        elif ship1=="Shuttle":
            self.shipone=Starship(name1,"Shuttle")
        elif ship1=="Stardestroyer":
            self.shipone=Starship(name1,"Stardestroyer")
        bot=random.randint(-1,1)
        if bot==1:
            self.shiptwo=Starship("Robot","Starfighter")
            bot_ship="Starfighter"
            print("Bot has chosen a Starfighter")
        elif bot==0:
            self.shiptwo=Starship("Robot","Shuttle")
            bot_ship="Shuttle"
            print("Bot has chose Shuttle")
        else:
            self.shiptwo=Starship("Robot","Stardestroyer")
            bot_ship="Stardestroyer"
            print("Bot has chosen Stardestroyer")  


        ship1=self.shipone.ship_type
        bot_ship=self.shiptwo.ship_type        
    def game(self):
        num_players=input("How many players are playing the game? ")
        if num_players==str(2):
            self.create_ships()
            while 1==1:
                self.shipone.return_status()
                self.shiptwo.return_status()
                action1=input("What would you like to do, Player 1? ")
                if action1=="Attack":
                    self.shipone.attack(self.shiptwo,self.shipone.max_damage,self.shipone.damage_cost)

                elif action1=="Recharge":
                    amount1=input("How much would you like to recharge? (You can't have more than initial amount ) ")
                    self.shipone.recharge(int(amount1),self.shipone.recharge_cost)
                
                self.shipone.return_status()
                self.shiptwo.return_status()  

                action2=input("What would you like to do, Player 2? ")
                if action2=="Attack":
                    self.shiptwo.attack(self.shipone,self.shiptwo.max_damage,self.shiptwo.damage_cost)
                
                elif action2=="Recharge":
                    amount2=input("How much would you like to recharge? (You can't have more than initial amount ) ")
                    self.shiptwo.recharge(str(amount2),self.shiptwo.recharge_cost)
                
                self.shipone.return_status()
                self.shiptwo.return_status()
        else:
            self.create_ship()
            while 1==1:
                action1=input("What would you like to do, Player 1? ")
                
                if action1=="Attack":
                    self.shipone.attack(self.shiptwo,self.shipone.max_damage,self.shipone.damage_cost)
                
                elif action1=="Recharge":
                    amount1=input("How much would you like to recharge? (You can't have more than initial amount ) ")
                    self.shipone.recharge(int(amount1), self.shipone.recharge_cost)
    
                self.shipone.return_status()
                self.shiptwo.return_status()
                if self.shiptwo.max_damage>=self.shipone.shield_strength:
                    self.shiptwo.attack(self.shipone,self.shiptwo.max_damage,self.shiptwo.damage_cost)
                elif ((self.shiptwo.original_strength+self.shipone.max_damage)/2)> self.shiptwo.shield_strength and self.shiptwo.energy-((((self.shiptwo.original_strength+self.shipone.max_damage)/2)-(self.shiptwo.shield_strength))*self.shiptwo.recharge_cost)>0:
                    self.shiptwo.recharge(((self.shiptwo.original_strength+self.shipone.max_damage)/2)-self.shiptwo.shield_strength,self.shiptwo.recharge_cost)
                elif ((self.shiptwo.original_strength+self.shipone.max_damage)/2)> self.shiptwo.shield_strength and self.shiptwo.energy-((((self.shiptwo.original_strength+self.shipone.max_damage)/2)-(self.shiptwo.shield_strength))*self.shiptwo.recharge_cost)<=0 and self.shiptwo.energy-(((self.shipone.max_damage+1)-(self.shiptwo.shield_strength))*self.shiptwo.recharge_cost)>0:
                    self.shiptwo.recharge((self.shipone.max_damage+1)-self.shiptwo.shield_strength,self.shiptwo.recharge_cost)
                elif ((self.shiptwo.original_strength+self.shipone.max_damage)/2)> self.shiptwo.shield_strength and self.shiptwo.energy-((((self.shiptwo.original_strength+self.shipone.max_damage)/2)-(self.shiptwo.shield_strength))*self.shiptwo.damage_cost)<=0 and self.shiptwo.energy-(((self.shipone.max_damage+1)-(self.shiptwo.shield_strength))*self.shiptwo.recharge_cost)<=0:
                    self.shiptwo.attack(self.shipone,self.shiptwo.max_damage,self.shiptwo.damage_cost)
                elif ((self.shiptwo.original_strength+self.shipone.max_damage)/2)<=self.shiptwo.shield_strength and self.shiptwo.energy>(self.shiptwo.damage_cost*self.shiptwo.max_damage):
                    self.shiptwo.attack(self.shipone,self.shiptwo.max_damage,self.shiptwo.damage_cost)
                elif  ((self.shiptwo.original_strength+self.shipone.max_damage)/2)<=self.shiptwo.shield_strength and self.shiptwo.energy<(self.shiptwo.damage_cost*self.shiptwo.max_damage) and self.shipone_shield_strength<=self.shiptwo.max_damage:
                    self.shiptwo.attack(self.shipone,self.shiptwo.max_damage,self.shiptwo.damage_cost)
                elif  ((self.shiptwo.original_strength+self.shipone.max_damage)/2)<=self.shiptwo.shield_strength and self.shiptwo.energy<(self.shiptwo.damage_cost*self.shiptwo.max_damage) and self.shipone_shield_strength>self.shiptwo.max_damage:
                    self.shiptwo.recharge(((self.shiptwo.energy-1)/self.shiptwo.recharge_cost),self.shiptwo.recharge_cost)
                else:
                    print("Attack")
                    self.shiptwo.attack(self.shipone,self.shiptwo.max_damage,self.shiptwo.damage_cost)

                self.shipone.return_status()
                self.shiptwo.return_status()    


                    

    
                        


    @staticmethod             
    def end():
        exit()


if __name__ == "__main__":
    main()
