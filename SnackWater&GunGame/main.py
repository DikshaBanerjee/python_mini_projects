import random;

def game(user, computer):
    if user == computer:
        return None
    
    #snack vs water
    if user == 's' and computer == 'w':
        return True
    if user == 'w' and computer == 's':
        return False
    #water vs gun
    if user == 'w' and computer == 'g':
        return True
    if user == 'g' and computer == 'w':
        return False
    #gun vs snack
    if user == 'g' and computer == 's':
        return True
    if user == 's' and computer == 'g':
        return False


Rnum = random.randint(1,3);

print("Computer turn: Snack(s), Water(w), Gun(g)");
if Rnum == 1:
    computer = 's';
elif Rnum == 2:
    computer = 'w';
else:
    computer = 'g';

user = input("Your turn: Snack(s), Water(w), Gun(g): ").lower();
 
result = game(user, computer);

print("\nYou choose:", user);
print("\nComputer choose:", computer);

if result is None:
    print("It's a Dwra!");
elif(result):
    print("You win.");
else:
    print("You lose.");