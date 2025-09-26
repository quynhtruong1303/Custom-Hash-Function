#
# Template of Custom Hash Function Lab in Python (with hash output to file)
#
import random
import time
import matplotlib.pyplot as plt

# 1. Custom hash function (To be implemented by student)
def custom_hash(input_string):
    """
    Custom polynomial rolling hash function for strings.
    """
    # Constants for polynomial rolling hash
    # p is a small prime number, m is a large prime number
    p = 31
    m = 2**61 - 1
    hash_value = 0
    p_power = 1

    for char in input_string:
        # Convert character to integer using ord()
        # and update hash value using polynomial rolling hash formula
        hash_value = (hash_value + (ord(char) * p_power)) % m
        p_power = (p_power * p) % m

    return hash_value

# 2. Generate test data
def generate_test_data(num_strings, string_length):
    # PUT YOUR NAME HERE
    yourname = "NhaTruong"
    return [yourname] + [''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=string_length)) for _ in range(num_strings)]

# 3. Evaluate hash function and write results to file
def evaluate_hash_function(hash_func, test_data, filename="hash_output.txt"):
    seen = set()
    collisions = 0
    with open(filename, "w") as f:
        f.write("InputString\tHashValue\n")
        for item in test_data:
            h = hash_func(item)
            if h in seen:
                collisions += 1
            seen.add(h)
            f.write(f"{item}\t{h}\n")
    return collisions

# 4. Visualize performance chart
def display_chart(performance):
    labels = list(performance.keys())
    times = list(performance.values())

    plt.bar(labels, times)
    plt.title("Hash Function Performance")
    plt.ylabel("Time (seconds)")
    plt.show()

# 5. Main
if __name__ == "__main__":
    test_data = generate_test_data(1000000, 7)
    performance = {}

    start = time.time()
    custom_collisions = evaluate_hash_function(custom_hash, test_data, filename="custom_hash_output.txt")
    end = time.time()
    performance["Custom"] = end - start

    start = time.time()
    builtin_collisions = evaluate_hash_function(hash, test_data, filename="builtin_hash_output.txt")
    end = time.time()
    performance["Built-in"] = end - start

    print(f"Custom Hash: {custom_collisions} collisions")
    print(f"Built-in Hash: {builtin_collisions} collisions")

    display_chart(performance)
