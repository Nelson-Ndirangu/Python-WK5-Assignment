from superhero import Superhero

def test_superhero():
    # Create an instance of the Superhero class
    hero = Superhero("Clark Kent", "Super Strength", "Metropolis")
    print("\n",hero.introduce(), hero.use_superpower(), hero.fight_nemesis())
test_superhero()