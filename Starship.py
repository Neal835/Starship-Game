# TODO: Update the main function to your needs or remove it.
import time
import random
def main() -> None:
    game1=Game()
    game1.game()
# make class    
class Starship():
  #set ship types
  def __init__(self,name ,ship_type, player_type):
    self.name=name
    self.ship_type=ship_type
    self.player_type=player_type
    self.status="Alive"
    if self.ship_type=="Starfighter":
        self.recharge_cost=0.25
        self.damage_cost=0.25
        self.max_damage=25
        self.original_strength=100
        self.energy=200
        self.shield_strength=100

    elif self.ship_type=="Shuttle":
        self.recharge_cost=1
        self.damage_cost=1
        self.max_damage=45
        self.original_strength=150
        self.energy=100
        self.shield_strength=150
    elif self.ship_type=="Stardestroyer":
        self.recharge_cost=1.5
        self.damage_cost=0.75
        self.max_damage=60
        self.original_strength=200
        self.energy=75
        self.shield_strength=200    
   #functions for ship actions     
  def change_energy(self,changeamount ):
        self.energy+=changeamount
        if self.energy<=0:
             print("The crew of the "+self.name+" has died!")
             self.status="Dead"
            
  def change_shield(self,changeamounts ):
        self.shield_strength+=changeamounts
        if self.shield_strength<=0:  
            print("The crew of the "+self.name+" has died! The ship can no longer play.")
            self.status="Dead"
            time.sleep(20)            
  def return_status(self):
    print("")
    print("The ship called the "+self.name+" has "+str(self.energy)+" energy left and "+str(self.shield_strength)+" shield strength. ")
    print("")
  def attack(self,target,damage,loss):
    print("The "+self.name+" has attacked the "+target.name+"  ")
    x=random.randint(0,6)
    if 6>x>=3:
        dp=0.9
        time.sleep(2)
        print("")
        print("Most of the attack went through")
    elif x<3:
        dp=0.5
        time.sleep(2)
        print("")
        print("The attack was only able to hit half the ship")
    else:
        dp=1 
        time.sleep(2)
        print("")
        print("The attack fully succeeded.")
    if self.player_type=="Human":
        if target.status=="Dead":
            print("You can not attack a dead ship. Your attack hit nothing")
        else:
            target.change_shield(-damage*dp)
            self.change_energy(-(loss*damage))
    else:
          target.change_shield(-damage*dp)
          self.change_energy(-(loss*damage))      
   
    
  def recharge(self,amount,loss):
    print("The "+self.name+" is recharging ")
    while int(amount)+self.shield_strength>self.original_strength:
      amount=input("Enter a smaller amount")
    else:
      self.change_shield(int(amount))
      self.change_energy(-(loss*int(amount)))
      
class Game():
    def __init__ (self):
        self.ship_list=[]
    

    def create_ships(self,num_players):
        
        for i in range(int(num_players)):
            # collect name of player and what ship they would like
            typeq=input("In this game, you will make starships and battle you're opponent. Is Player "+str(i+1)+" a Bot, or Human? ")
            #check if human
            if typeq=="Human":
                nameq=input(" Player "+str(i+1)+", enter the name of your ship ")
                print("")
                shipq=input("Now that you have entered your name, what type of ship would you like? Say Starfighter for an agile ship that have a weak shield easy to recharge and a medium attack, Stardestroyer for a strong shield and attack very hard to recharge, or Shuttle for a ship medium in each category  ")
                print("")
                ship=Starship(nameq,shipq,typeq)
                self.ship_list.append(ship)
            else:
                bot=random.randint(-1,1)
                if bot==1:
                    ship=Starship("Robot"+str(i+1)+"","Starfighter","Bot")
                    print("The Robot"+str(i+1)+" has chosen Starfighter ")
                    self.ship_list.append(ship)
                elif bot==0:
                    ship=Starship("Robot"+str(i+1)+"","Shuttle","Bot")
                    print("The Robot"+str(i+1)+" has chosen Shuttle ")
                    self.ship_list.append(ship)
                else:
                    ship=Starship("Robot"+str(i+1)+"","Stardestroyer","Bot")
                    print("The Robot"+str(i+1)+" has chosen Stardestroyer ")
                    self.ship_list.append(ship)

    

    def death_check(self):
                a=0
                for i in range(len(self.ship_list)):
                    if self.ship_list[i].status=="Alive":
                        a+=1
                        d=i
                if a==1:
                    print("The  "+self.ship_list[d].name+" is the last standing ship and winner. ")
                    Game.end()

        
    def game(self):
        num_players=input("How many players are playing the game? (For a one player-mode say 2 and make one of the players a bot.) ")
    
           
        self.create_ships(num_players)
        while 1==1:
            #return status of all players
            for i in range(int(num_players)):
                if self.ship_list[i].status=="Alive":
                    self.ship_list[i].return_status() 
                #ask what action it would like to do   
            for i in range(int(num_players)):
                time.sleep(5)
                self.death_check()
                if self.ship_list[i].status=="Alive":     
                    if self.ship_list[i].player_type=="Human":     
                        action=input("What would you like to do Player"+str(i+1)+" (Attack, or Recharge) ")
                        if action=="Attack":
                            target=input("What is the number of the player you want to attack? ")
                            self.ship_list[i].attack(self.ship_list[int(target)-1],self.ship_list[i].max_damage,self.ship_list[i].damage_cost)
                            for h in range(len(self.ship_list)):
                                if self.ship_list[h].status=="Alive":
                                    self.ship_list[h].return_status()    
                        elif action=="Recharge":
                            amount=input("How much would you like to recharge? (You can't have more than initial amount ) ")
                            self.ship_list[i].recharge(int(amount),self.ship_list[i].recharge_cost)
                            for h in range(len(self.ship_list)):
                                if self.ship_list[h].status=="Alive":
                                    self.ship_list[h].return_status()
                    else:
                        m=0
                        w=200
                        weakest_ship=-1
                        for j in range(int(num_players)):
                            if self.ship_list[j].status=="Alive":
                                #check if there is a ship that can kill it on next turn
                                if self.ship_list[j].max_damage>=self.ship_list[i].shield_strength and i!=j:
                                    if self.ship_list[j].max_damage>m:
                                        m=self.ship_list[j].max_damage
                                # check if there is a ship it can kill        
                                if self.ship_list[i].max_damage>=self.ship_list[j].shield_strength and i!=j:
                                    if self.ship_list[j].shield_strength<w:
                                        w=self.ship_list[j].shield_strength
                                        weakest_ship=j

                            
    
                        # if a ship can be killed, kill it    
                        if weakest_ship>-1:
                            self.ship_list[i].attack(self.ship_list[weakest_ship], self.ship_list[i].max_damage, self.ship_list[i].damage_cost)
                            for h in range(len(self.ship_list)):
                                if self.ship_list[h].status=="Alive":
                                    self.ship_list[h].return_status()
                        # if the ship can be killed, recharge to at least 20 more      
                        elif m>0 and self.ship_list[i].energy - self.ship_list[i].recharge_cost*((m-self.ship_list[i].shield_strength)+20)>0:
                            self.ship_list[i].recharge((m-self.ship_list[i].shield_strength)+20,self.ship_list[i].recharge_cost)
                            for h in range(len(self.ship_list)):
                                if self.ship_list[h].status=="Alive":
                                    self.ship_list[h].return_status()
                            # if the ship can be killed but can't recharge to at least 20 more, recharge to mininum amount for survival
                        elif m>0 and self.ship_list[i].energy - self.ship_list[i].recharge_cost*((m-self.ship_list[i].shield_strength)+20)<=0 and self.ship_list[i].energy-(((m-self.ship_list[i].shield_strength)+(((1-self.ship_list[i].energy)/(-1*self.ship_list[i].recharge_cost))+self.s-self.ship_list[i].shield_strength))*self.ship_list[i].recharge_cost)>0:
                            self.ship_list[i].recharge((m-self.ship_list[i].shield_strength)+(((1-self.ship_list[i].energy)/(-1*self.ship_list[i].recharge_cost))+self.s-self.ship_list[i].shield_strength),self.ship_list[i].recharge_cost)
                            for h in range(len(self.ship_list)):
                                if self.ship_list[h].status=="Alive":
                                    self.ship_list[h].return_status()             
                        else:
                            r=random.randint(0,len(self.ship_list)-1)
                            while 1==1:
                                if r !=i:
                                    self.ship_list[i].attack(self.ship_list[r], self.ship_list[i].max_damage, self.ship_list[i].damage_cost)
                                    for h in range(len(self.ship_list)):
                                        if self.ship_list[h].status=="Alive":
                                            self.ship_list[h].return_status()
                                    break
                                else:
                                    r=random.randint(0,len(self.ship_list)-1)

            

    @staticmethod             
    def end():
        exit()


if __name__ == "__main__":
    main()
