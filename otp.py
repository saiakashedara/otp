import random
import time

# Step 1: Generate OTP
otp = random.randint(1000, 9999)
print("Your OTP is:", otp)  # (In real apps, send this via SMS or email)

# Step 2: Record the time when OTP was created
otp_time = time.time()

# Step 3: Ask user to enter OTP
user_otp = int(input("Enter the OTP: "))

# Step 4: Check time difference
current_time = time.time()
time_diff = current_time - otp_time

# Step 5: Verify OTP and time limit
if time_diff > 30:
    print("⏰ OTP expired! Please request a new one.")
elif user_otp == otp:
    print("✅ OTP Verified Successf51ully!")
else:
    print("❌ Incorrect OTP. Try again.")

    
