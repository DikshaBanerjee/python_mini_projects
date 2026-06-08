import random;
import time;

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "Lorem ipsum dolor sit amet, consectetur adipiscing elit.", 
    "Python is a great programming language for beginners.",
    "Artificial intelligence is transforming the world."
]

def measure_accuracy(user_input, test_sentence):
    correct_chars = sum(1 for a, b in zip(user_input, test_sentence) if a == b)
    accuracy = (correct_chars / len(test_sentence)) * 100 if test_sentence else 0
    return accuracy

def typing_test():
    sentence = random.choice(sentences)
    print("Type the following sentence:")
    print(sentence)
    input("Press Enter when you are ready...")
    
    start_time = time.time()
    user_input = input("\nYour input: ")
    end_time = time.time()
    
    time_taken = end_time - start_time
    words_typed = len(user_input.split())
    wpm = (words_typed / time_taken) * 60
    
    print(f"Time taken: {time_taken:.2f} seconds")
    print(f"Words per minute: {wpm:.2f}")
    accuracy = measure_accuracy(user_input, sentence)
    print(f"Accuracy: {accuracy:.2f}%");
   

typing_test();

