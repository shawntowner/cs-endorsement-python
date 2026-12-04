# Lab 8: What Would You Do?
# A short quiz for students about cyberbullying and positive online behavior.
# Each scenario is a dictionary. The program asks each one and explains the best choice.

scenarios = [
    {
        "situation": "Someone posts an embarrassing photo of a classmate in the class group chat. Other people start adding laughing reactions.",
        "choices": [
            "Add a laughing reaction so you fit in.",
            "Leave the chat and say nothing.",
            "Don't react, save a screenshot, and tell a trusted adult.",
        ],
        "best": 3,
        "why": "Every reaction spreads the post further. A screenshot keeps the evidence, and a trusted adult can get the photo taken down and check on the classmate.",
    },
    {
        "situation": "A player you don't know sends you mean messages every time you join an online game.",
        "choices": [
            "Send mean messages back.",
            "Block and report the player, then tell a trusted adult.",
            "Stop playing the game forever.",
        ],
        "best": 2,
        "why": "Answering back usually makes it worse. Blocking stops the messages, and a report lets the game remove the account.",
    },
    {
        "situation": "A classmate posts a video about their mental health, and a few people in the comments are mocking them. You notice others liking the mean comments.",
        "choices": [
            "Scroll past it; it's not your problem and commenting could make you a target too.",
            "Leave a supportive comment, report the harmful ones, and check in with the classmate privately.",
            " Argue with the trolls in the comments until they stop."
         ],
        "best": 2,
        "why": "Being a good digital citizen means using your voice to make the internet kinder, not just avoiding harm."
    },
    {
        "situation": "A friend forwards you a screenshot of an unflattering photo of another classmate and dares you to post it in the class group chat for laughs.",
         "choices": [
            "Post it; everyone will find it funny and it's already circulating.",
            "Delete it and tell your friend it's not okay to share, and privately check if the classmate knows.",
            "Forward it to a few close friends only, not the whole class."
        ],
        "best": 2,
        "why": "Sharing embarrassing images without consent is cyberbullying and can have serious consequences for the person targeted, including at school and legally."
    },
    {
        "situation": "You get a DM from someone claiming to be a classmate, asking for a photo of your student ID to 'confirm you're really you' for a group chat.",
        "choices": [
            "Send a photo of the ID with part of it covered.",
            "Refuse, verify with the classmate in person or through their known account, and report the account.",
            "Send it; it's just a school ID, not a credit card."
        ],
        "best": 2,
        "why": "Student IDs reveal your full name, school, and ID number, which scammers use for impersonation and phishing."
    }
]


def ask(scenario, number):
    """Show one scenario, ask for a choice, and return True if the best choice was picked."""
    print()
    print("Scenario", number)
    print(scenario["situation"])
    choice_number = 1
    for choice in scenario["choices"]:
        print(" ", str(choice_number) + ")", choice)
        choice_number = choice_number + 1
    answer = input("Your choice (type the number): ")
    while not answer.isdigit() or int(answer) < 1 or int(answer) > len(scenario["choices"]):
        answer = input("Type one of the choice numbers: ")
    if int(answer) == scenario["best"]:
        print("Good choice.", scenario["why"])
        return True
    else:
        print("The best choice is " + str(scenario["best"]) + ".", scenario["why"])
        return False


print("What Would You Do?")
print("Read each situation and choose what you would do.")
correct = 0
number = 1
for scenario in scenarios:
    if ask(scenario, number):
        correct = correct + 1
    number = number + 1

print()
print("You chose the best answer in", correct, "of", len(scenarios), "scenarios.")
