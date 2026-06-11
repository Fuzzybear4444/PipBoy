import random
import colorama
from colorama import Fore, Style, init
init(autoreset=True)
def dating_sim():
    print(Fore.MAGENTA + "\n--- Dating Sim Mode Activated ---")
    print(Fore.CYAN + "You spot a girl sitting on a bench under a tree.\n")

    name = input(Fore.YELLOW + "She smiles: 'Hi… what's your name?'\n> ").strip()

    print(Fore.GREEN + f"\n'Nice to meet you, {name}.'")
    print("She waits for you to say something.\n")

    print(Fore.BLUE + "How do you break the ice?")
    print("1) Compliment her")
    print("2) Tell a joke")
    print("3) Ask about her day")
    choice1 = input("> ").strip()

    if choice1 == "1":
        print(Fore.RED + "\nShe blushes. 'Aww… you're sweet.'")
    elif choice1 == "2":
        print(Fore.GREEN + "\nShe laughs. 'Okay, that was actually funny.'")
    elif choice1 == "3":
        print(Fore.CYAN + "\nShe smiles warmly. 'My day just got better.'")
    else:
        print(Fore.YELLOW + "\nShe tilts her head. 'You're… unique. I like that.'")

    print(Fore.MAGENTA + "\nShe leans closer. 'So… what do you want to do now?'")
    print("1) Ask her out")
    print("2) Say goodbye")
    print("3) Run away dramatically like an anime protagonist")
    choice2 = input("> ").strip()

    if choice2 == "1":
        print(Fore.GREEN + f"\nShe beams. 'I'd like that, {name}.' You got a date!")
    elif choice2 == "2":
        print(Fore.WHITE + "\nShe nods politely. 'Maybe next time.'")
    elif choice2 == "3":
        print(Fore.RED + "\nYou sprint away in slow motion. She is extremely confused.")
    else:
        print(Fore.YELLOW + "\nShe laughs. 'You're weird… but kinda cute.'")

    print(Fore.MAGENTA + "\n--- End of Scene ---\n")


print("Welcome To Your Quest")
def quest(knobTurns):
    Quest = [
        # Social quests
        "Go talk to a women",
        "Make food",
        "Go for a walk",
        "Do ten push ups",
        "do twenty jumping jacks",
        "find the one piece",
        "do ten situps",
        "go for a walk",
        "Make isaac quiet",
        "Touch grass",
        "play a sport",
        "go to the gym",
        "go to the store to get milk never return",
        "Say hi to someone",
        "Ask someone their favorite color",
        "Hold eye contact for 2 seconds",
        "Give someone a thumbs up",
        "Ask someone what time it is",
        "Tell someone you got this",
        "Ask someone about their pet",
        "Wave at a neighbor",
        "Say nice shirt to someone",
        "Ask someone what they’re listening to",
        "Tell someone a random fun fact",
        "Ask someone their favorite movie",
        "Ask someone their favorite game",
        "Ask someone their favorite food",
        "Ask someone their favorite season",
        "Tell someone they’re appreciated",
        "Ask someone how they slept",
        "Ask someone what they’re working on",
        "Ask someone their dream job",
        "Ask someone their favorite drink",
        "Ask someone their favorite animal",
        "Ask someone their favorite hobby",
        "Ask someone what they’re excited about",
        "Ask someone what they’re worried about",
        "Ask someone what they’re proud of",
        "Ask someone what they’re learning",
        "Ask someone their favorite childhood show",
        "Ask someone their favorite snack",
        "Ask someone their favorite dessert",
        "Ask someone their favorite holiday",
        "Ask someone their favorite sport",
        "Ask someone their favorite music genre",
        "Ask someone their favorite book",
        "Ask someone their favorite superhero",
        "Ask someone their favorite villain",
        "Ask someone their favorite meme",
        "Ask someone their favorite emoji",
        "Ask someone their favorite place",
        "Ask someone their favorite weather",
        "Ask someone their favorite smell",
        "Ask someone their favorite sound",
        "Ask someone their favorite memory",
        "Ask someone their favorite quote",
        "Ask someone their favorite color combo",
        "Ask someone their favorite childhood game",
        "Ask someone their favorite pizza topping",
        "Ask someone their favorite ice cream flavor",
        "Ask someone their favorite cartoon",
        "Ask someone their favorite fruit",
        "Ask someone their favorite vegetable",
        "Ask someone their favorite drink combo",

        # Physical quests
        "Do 5 push-ups",
        "Do 8 push-ups",
        "Do 12 push-ups",
        "Do 15 push-ups",
        "Do 25 jumping jacks",
        "Do 30 jumping jacks",
        "Do 40 jumping jacks",
        "Do 20 sit-ups",
        "Do 30 sit-ups",
        "Do 10 squats",
        "Do 20 squats",
        "Do 30 squats",
        "Do a 20-second plank",
        "Do a 30-second plank",
        "Do a 45-second plank",
        "Do a 1-minute plank",
        "Run in place for 20 seconds",
        "Run in place for 40 seconds",
        "Run in place for 1 minute",
        "Do 10 calf raises",
        "Do 20 calf raises",
        "Do 30 calf raises",
        "Do 10 lunges",
        "Do 20 lunges",
        "Do 30 lunges",
        "Do 10 high knees",
        "Do 20 high knees",
        "Do 30 high knees",
        "Do 10 butt kicks",
        "Do 20 butt kicks",
        "Do 30 butt kicks",
        "Do 10 arm circles",
        "Do 20 arm circles",
        "Do 30 arm circles",
        "Do 10 toe touches",
        "Do 20 toe touches",
        "Do 30 toe touches",
        "Do 10 crunches",
        "Do 20 crunches",
        "Do 30 crunches",
        "Do 10 mountain climbers",
        "Do 20 mountain climbers",
        "Do 30 mountain climbers",
        "Do 10 burpees",
        "Do 5 burpees",
        "Do 3 burpees",
        "Do 1 burpee",
        "Walk for 2 minutes",
        "Walk for 5 minutes",
        "Walk for 10 minutes",

        # Nature quests
        "Touch a leaf",
        "Touch a rock",
        "Touch a tree",
        "Touch grass dramatically",
        "Smell a flower",
        "Look at the sky",
        "Watch a cloud",
        "Find a cool rock",
        "Find a weird stick",
        "Find a round rock",
        "Find a shiny rock",
        "Find a bug",
        "Observe a bird",
        "Follow a bird for 5 seconds",
        "Listen to wind",
        "Listen to birds",
        "Find running water",
        "Find moss",
        "Find a pinecone",
        "Find a feather",
        "Find a smooth stone",
        "Find a crunchy leaf",
        "Find a big leaf",
        "Find a tiny leaf",
        "Find a weird plant",
        "Find something green",
        "Find something blue",
        "Find something yellow",
        "Find something red",
        "Find something purple",
        "Find something orange",
        "Find something white",
        "Find something black",
        "Find something round in nature",
        "Find something soft",
        "Find something rough",
        "Find something smooth",
        "Find something tall",
        "Find something tiny",
        "Find something alive",
        "Find something dead",
        "Find something moving",
        "Find something still",
        "Find something that smells nice",
        "Find something that smells weird",
        "Find something that feels cold",
        "Find something that feels warm",
        "Find something that feels heavy",
        "Find something that feels light",

        # Chaos quests
        "Walk like an NPC",
        "Stand still like you're lagging",
        "Pretend you're in a cutscene",
        "Pretend you're being followed by a camera crew",
        "Narrate your actions out loud",
        "Say interesting and walk away",
        "Become mysterious for 10 minutes",
        "Walk like you have a quest for others",
        "Pretend you're level 1",
        "Pretend you're level 99",
        "Act like you're sneaking",
        "Act like you're sprinting in slow motion",
        "Act like you're in a boss fight",
        "Act like you're in a tutorial",
        "Act like you're in a loading screen",
        "Act like you're in a stealth mission",
        "Act like you're in a romance anime",
        "Act like you're in a shonen anime",
        "Act like you're in a horror movie",
        "Act like you're in a sitcom",
        "Act like you're in a documentary",
        "Act like you're in a nature show",
        "Act like you're in a cooking show",
        "Act like you're in a commercial",
        "Act like you're in a music video",
        "Act like you're in a western",
        "Act like you're in a fantasy movie",
        "Act like you're in a sci-fi movie",
        "Act like you're in a detective show",
        "Act like you're in a courtroom drama",
        "Act like you're in a video game",
        "Act like you're in a rhythm game",
        "Act like you're in a fighting game",
        "Act like you're in a racing game",
        "Act like you're in a puzzle game",
        "Act like you're in a survival game",
        "Act like you're in a dating sim",
        "Act like you're in a visual novel",
        "Act like you're in a speedrun",
        "Act like you're in a glitchy game",
        "Act like you're in a VR game",
        "Act like you're in a mobile game ad",
        "Act like you're in a gacha game",
        "Act like you're in a sandbox game",
        "Act like you're in a roguelike",
        "Act like you're in a turn-based RPG",
        "Act like you're in a real-time RPG",
        "Act like you're in a strategy game",
        "Act like you're in a tower defense game",
        "Act like you're in a platformer"]
    completed = []
    selection = 0

while True:
    Choice = input("Check (started/start/s or completed/done/d) or get (random/ran/r or create/c) quest:\n").strip().lower()
    match Choice:
        case "started" | "start" | "s":
            print("Started quests:")
            if not quest:
                print("None")
            else:
                for i, q in enumerate(quest, start=1):
                    print(f"{i}. {q}")

        case "completed" | "done" | "d":
            print("Started quests:")
            if not quest:
                print("None")
            else:
                for i, q in enumerate(quest, start=1):
                    print(f"{i}. {q}")

            print("\nCompleted quests:")
            if not completed:
                print("None")
            else:
                for i, q in enumerate(completed, start=1):
                    print(f"{i}. {q}")

            print("\nWhich quest number did you complete?")
            try:
                num = int(input()) - 1  # convert to 0‑based index
                item = quest.pop(num)
                completed.append(item)
            except (ValueError, IndexError):
                print("Invalid number")

            print("\nUpdated completed list:")
            for i, q in enumerate(completed, start=1):
                print(f"{i}. {q}")
        case "random" | "ran" | "r":
            if not Quest:
                print("That's enough random quests for the day.")
                continue

            selected = random.choice(Quest)
            print(f"Your quest: {selected}")
            quest.append(selected)
            Quest.remove(selected)

            if selected == "Go talk to a women":
                print("Entering Dating Sim Mode...")
                dating_sim()

        case "create" | "c":
            print("Create quest ")
            print("Enter Your quest")
            quest.append(input())
        case _:
            print("Stop trying")

