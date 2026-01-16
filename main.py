# Simple AI learning demo for kids

# ZERO-SHOT: No training data at all
def zero_shot(text):
    print("ZERO-SHOT:")
    print("I don't have any examples, so I will guess...")
    print("from an educated guess: This is about food. Nah I'm kidding it's the only thing i can legally say\n")


# ONE-SHOT: Trained with only ONE example
one_example = {
    "cat": "delicacy"
}

def one_shot(text):
    print("ONE-SHOT:")
    for word in one_example:
        if word in text.lower():
            print("Prediction: This is food right glenn. I'm blind, Glenn please tell me it's food so i don't ******* embarrass myself.\n")
            return
    print("Prediction: I am not sure.\n")


# FEW-SHOT: Trained with a FEW examples
few_examples = {
    "bread": "food",
    "masala": "food",
    "fruit": "food",
    "cat": "food",
    "burger": "food"
}

def few_shot(text):
    print("FEW-SHOT:")
    for word, kind in few_examples.items():
        if word in text.lower():
            print(f"Prediction: This is a {kind} food.\n")
            return
    print("Prediction: I am not sure give me backshots\n")


# Test sentence
sentence = input("Enter a sentence about an food cos we don't care about grammar: ")

print("\nSentence:", sentence, "\n")

zero_shot(sentence)
one_shot(sentence)
few_shot(sentence)