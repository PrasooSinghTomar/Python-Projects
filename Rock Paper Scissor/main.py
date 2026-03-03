import random

def play():
    user = input("What is your choice? 'R' is for rock, 'P' is for paper, and 'S' is for scissors:\n ").upper
    computer = random.choice(["R", "P", "S"])

    #rock > scissors
    #scissors > paper
    #paper > rock

    if user == computer:
        return "It's a tie"
    
    def Is_win(player, opponent):
        #return true if the player wins
        #winning conditions: r > s, s > p, p > r
        if (player == "R" and opponent == "S") or (player == "S" and opponent == "P") or (player == "P" and opponent == "R"):
            return True

    if Is_win(user, computer):
        return "You won!"
    
    return "You lost!"
    
print(play())