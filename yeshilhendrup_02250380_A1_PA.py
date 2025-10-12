import urllib.request

def is_perfect_number(n):
    
    if n < 2:
        return False
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum == n

def perfect_number_sum_calculator():
    try:
        start = int(input("Enter the start of range (positive integer): "))
        end = int(input("Enter the end of range (positive integer): "))
        if start < 1 or end < 1:
            print("Both numbers must be positive integers.")
            return
        if start > end:
            print("Start of range must be less than or equal to end.")
            return

        perfect_numbers = [num for num in range(start, end + 1) if is_perfect_number(num)]
        total_sum = sum(perfect_numbers)

        if perfect_numbers:
            print(f"Perfect numbers between {start} and {end}: {perfect_numbers}")
        else:
            print(f"No perfect numbers found between {start} and {end}.")
        print(f"Sum of perfect numbers in the range: {total_sum}")

    except ValueError:
        print("Invalid input. Please enter valid integers.")

def weight_unit_converter():
    try:
        value = float(input("Enter the weight value: "))
        direction = input("Convert from (K for kg to lb, P for lb to kg): ").strip().upper()
        
        if direction == 'K':
            converted = round(value * 2.20462, 2)
            print(f"{value} kilograms = {converted} pounds")
        elif direction == 'P':
            converted = round(value / 2.20462, 2)
            print(f"{value} pounds = {converted} kilograms")
        else:
            print("Invalid conversion direction. Use 'K' or 'P'.")
    except ValueError:
        print("Invalid input. Please enter a numeric weight value.")

def vowel_counter():
    text = input("Enter any word or sentence: ")
    vowels = 'aeiou'
    count = sum(1 for ch in text.lower() if ch in vowels)
    print(f"Number of vowels: {count}")

def average_and_range_finder():
    try:
        count = int(input("How many numbers will you enter? "))
        if count <= 0:
            print("Please enter a number greater than 0.")
            return
        
        numbers = []
        for i in range(count):
            while True:
                try:
                    num = float(input(f"Enter number {i+1}: "))
                    numbers.append(num)
                    break
                except ValueError:
                    print("Invalid input. Please enter a numeric value.")
        
        average = sum(numbers) / count
        range_value = max(numbers) - min(numbers)

        print(f"Average: {round(average, 2)}, Range: {round(range_value, 2)}")

    except ValueError:
        print("Invalid input. Please enter an integer for count.")

def string_reverser_with_word_count():
    text = input("Enter a string: ")
    reversed_text = text[::-1]  # Reverse entire string including spaces
    word_count = len(text.split())  # split() by default handles multiple spaces
    print(f"Reversed string: {reversed_text}")
    print(f"Word count: {word_count}")

def specific_word_counter():
    # You must provide a valid raw file URL here for this to work
    url = "https://gist.githubusercontent.com/konrados/a1289ade329ac6f4598ebf5ee3dbcb3c/raw/YOUR_RAW_FILENAME_HERE"

    try:
        response = urllib.request.urlopen(url)
        text = response.read().decode('utf-8').lower()  # lowercase for case-insensitive matching

        words = text.split()
        target_words = ["is", "are", "has", "have"]
        counts = {word: words.count(word) for word in target_words}

        print("Occurrences of specific words:")
        for word, count in counts.items():
            print(f"'{word}': {count}")

    except Exception as e:
        print(f"Error fetching or processing the file: {e}")

def main_menu():
    while True:
        print("Select a function (1-6):")
        print("1. Calculate sum of perfect numbers")
        print("2. Convert weight units")
        print("3. Count vowels in string")
        print("4. Find average and range of numbers")
        print("5. Reverse string and count words")
        print("6. Count specific words in text file")
        print("0. Exit program")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            perfect_number_sum_calculator()
        elif choice == '2':
            weight_unit_converter()
        elif choice == '3':
            vowel_counter()
        elif choice == '4':
            average_and_range_finder()
        elif choice == '5':
            string_reverser_with_word_count()
        elif choice == '6':
            specific_word_counter()
        elif choice == '0':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 0 to 6.")

        again = input("Would you like to try another function? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for using the program!")
            break

if __name__ == "__main__":
    main_menu()
