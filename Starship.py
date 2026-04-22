# TODO: Update the main function to your needs or remove it.
import time

def main() -> None:
    game1=Game()
    game1.game()
class Starship():
  def __init__(self,name,shield_strength,energy,original_strength, ship_type):
    self.name=name
    self.shield_strength=shield_strength
    self.energy=energy
    self.original_strength=original_strength
    self.ship_type=ship_type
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
      return("Enter a smaller amount. The ship can not hold that much strength")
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
            self.shipone=Starship(name1,50,200,50,"Starfighter")
        elif ship1=="Shuttle":
            self.shipone=Starship(name1,100,100,100,"Shuttle")
        elif ship1=="Stardestroyer":
            self.shipone=Starship(name1,200,75,200,"Stardestroyer")
        if ship2=="Starfighter":
            self.shiptwo=Starship(name2,50,200,50,"Starfighter")
        elif ship2=="Shuttle":
            self.shiptwo=Starship(name2,100,100,100,"Shuttle")
        elif ship2=="Stardestroyer":
            self.shiptwo=Starship(name2,200,75,200,"Stardestroyer")
        ship1=self.shipone.ship_type
        ship2=self.shiptwo.ship_type
    def game(self):
        self.create_ships()
        while 1==1:
            self.shipone.return_status()
            self.shiptwo.return_status()
            action1=input("What would you like to do, Player 1? ")
            if action1=="Attack" and self.shipone.ship_type=="Starfighter":
                self.shipone.attack(self.shiptwo,30,0.1)
            elif action1=="Attack" and self.shipone.ship_type=="Stardestroyer":
                self.shipone.attack(self.shiptwo,60,0.02)
            elif action1=="Attack" and self.shipone.ship_type=="Shuttle":
                self.shipone.attack(self.shiptwo,45,0.1)
            elif action1=="Recharge" and self.shipone.ship_type=="Starfighter":
                amount1=input("How much would you like to recharge? (You can't have more than initial amount ) ")
                self.shipone.recharge(int(amount1),0.5)
            elif action1=="Recharge" and self.shipone.ship_type=="Stardestroyer":
                amount1=input("How much would you like to recharge? (You can't have more than initial amount ) ")
                self.shipone.recharge(int(amount1),1.5)
            elif action1=="Recharge" and self.shipone.ship_type=="Shuttle":
                amount1=input("How much would you like to recharge? (You can't have more than initial amount ) ")
                self.shipone.recharge(int(amount1),1)  
            self.shipone.return_status()
            self.shiptwo.return_status()  

            action2=input("What would you like to do, Player 2? ")
            if action2=="Attack" and self.shiptwo.ship_type=="Starfighter":
                self.shiptwo.attack(self.shipone,30,0.1)
            elif action2=="Attack" and self.shiptwo.ship_type=="Stardestroyer":
                self.shiptwo.attack(self.shipone,60,0.02)
            elif action2=="Attack" and self.shiptwo.ship_type=="Shuttle":
                self.shiptwo.attack(self.shipone,45,0.1)
            elif action2=="Recharge" and self.shiptwo.ship_type=="Starfighter":
                amount2=input("How much would you like to recharge? (You can't have more than initial amount ) ")
                self.shiptwo.recharge(str(amount2),0.5)
            elif action2=="Recharge" and self.shiptwo.ship_type=="Stardestroyer":
                amount2=input("How much would you like to recharge? (You can't have more than initial amount ) ")
                self.shiptwo.recharge(str(amount2),1.5)
            elif action2=="Recharge" and self.shiptwo.ship_type=="Shuttle":
                amount2=input("How much would you like to recharge? (You can't have more than initial amount ) ")
                self.shiptwo.recharge(str(amount2),1)    
            self.shipone.return_status()
            self.shiptwo.return_status() 
    @staticmethod             
    def end():
        exit()


if __name__ == "__main__":
    main()
