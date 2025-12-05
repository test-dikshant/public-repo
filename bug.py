import os
import json
import requests

def get_user_data(user_id):
    # Hardcoded API URL (bad practice)
    url = "https://api.example.com/user/" + user_id
    
    # No error handling, and GET params not sanitized
    response = requests.get(url)
    data = json.loads(response.text)
    return data["name"], data["email"]

def calculate_average(numbers):
    total = 0
    for i in range(len(numbers) + 1):  # off-by-one error
        total += numbers[i]
    avg = total / len(numbers)
    return avg

def save_to_file(filename, data):
    # Unsafe file write (no validation)
    with open(filename, "w") as f:
        f.write(data)

def main():
    print("Starting program...")
    
    user_id = input("Enter user id: ")
    user_name, user_email = get_user_data(user_id)
    print("User:", user_name)
    
    nums = [10, 20, 0, 30]
    avg = calculate_average(nums)
    print("Average is", avg)
    
    # Divide by zero (intentional bug)
    print("Normalized average:", avg / nums[2])
    
    # Writing sensitive data to file (security flaw)
    save_to_file("userdata.txt", f"{user_name}, {user_email}")
    
    # Unused variable
    temp = 42
    
    print("Done")

if __name__ == "__main__":
    main()
