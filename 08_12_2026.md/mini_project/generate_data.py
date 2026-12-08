
# Import pandas to create and manage CSV data
import pandas as pd

# Import random to generate random sample values
import random

# Import datetime and timedelta to generate random call dates
from datetime import datetime, timedelta

# Import Path to create the file path safely
from pathlib import Path


# --------------------------------------------------
# STEP 1: CREATE SAMPLE CALL CENTRE CONVERSATIONS
# --------------------------------------------------

# These are fictional conversations between customers and agents.
# We will randomly select one conversation for each call.

conversations = [

    [
        "Customer: Hello, my internet is not working.",
        "Agent: Good morning! I am happy to help you.",
        "Agent: Could you please verify your account number?",
        "Customer: Yes, it is 123456.",
        "Agent: I understand your concern. Let me check.",
        "Agent: I have restarted your connection.",
        "Customer: Thank you, it is working now.",
        "Agent: You are welcome. Have a nice day!"
    ],

    [
        "Customer: I want to know my bill amount.",
        "Agent: Hello! Thank you for calling us.",
        "Agent: May I verify your registered phone number?",
        "Customer: Yes, it is 9876543210.",
        "Agent: Your current bill is 850 rupees.",
        "Customer: Okay, thank you.",
        "Agent: Is there anything else I can help you with?",
        "Agent: Thank you for calling. Goodbye!"
    ],

    [
        "Customer: My order has not arrived.",
        "Agent: Hello! How can I assist you today?",
        "Agent: Could you share your order ID?",
        "Customer: It is ORD456.",
        "Agent: I understand the delay is frustrating.",
        "Agent: Your order will arrive tomorrow.",
        "Customer: Okay, thanks.",
        "Agent: Thank you for your patience. Goodbye!"
    ],

    [
        "Customer: I cannot log into my account.",
        "Agent: Good afternoon! I can help you.",
        "Agent: Please confirm your registered email.",
        "Customer: user@example.com.",
        "Agent: I understand the issue.",
        "Agent: I have sent a password reset link.",
        "Customer: I received it. Thank you.",
        "Agent: Glad to help. Have a great day!"
    ]
]


# --------------------------------------------------
# STEP 2: CREATE AN EMPTY LIST FOR CALL RECORDS
# --------------------------------------------------

# This list will store all 100 generated call records.

records = []


# --------------------------------------------------
# STEP 3: GENERATE 100 RANDOM CALL RECORDS
# --------------------------------------------------

# The loop runs 100 times to create 100 different call records.

for i in range(1, 101):

    # Select one conversation randomly from the list.
    conversation = random.choice(conversations)

    # Create one call record with all required columns.
    record = {

        # Generate a unique call ID such as CALL001, CALL002.
        "call_id": f"CALL{i:03d}",

        # Randomly assign one of 10 agents.
        "agent_id": f"AGENT{random.randint(1, 10):02d}",

        # Generate a random date within the year 2026.
        "call_date": (
            datetime(2026, 1, 1)
            + timedelta(days=random.randint(0, 300))
        ).strftime("%Y-%m-%d"),

        # Generate a random call duration between 60 and 600 seconds.
        "duration_sec": random.randint(60, 600),

        # Join all conversation lines into one transcript.
        "transcript": "\n".join(conversation),

        # Randomly mark the call as resolved or not resolved.
        "resolved": random.choice(["Yes", "No"])
    }

    # Add the generated record to the records list.
    records.append(record)


# --------------------------------------------------
# STEP 4: CONVERT RECORDS INTO A PANDAS DATAFRAME
# --------------------------------------------------

# A DataFrame organizes the records into rows and columns.

df = pd.DataFrame(records)


# --------------------------------------------------
# STEP 5: SAVE THE DATA INTO A CSV FILE
# --------------------------------------------------

# Define the location where the CSV file should be saved.
output_path = Path("data") / "call_transcripts.csv"

# Save the DataFrame as a CSV file.
# index=False prevents pandas from adding an extra index column.
df.to_csv(output_path, index=False)


# --------------------------------------------------
# STEP 6: DISPLAY THE RESULT
# --------------------------------------------------

# Print a success message after creating the CSV file.
print("100 sample call records created successfully!")

# Display the location of the saved CSV file.
print(f"File saved at: {output_path}")

# Display the first five records to check the generated data.
print("\nFirst five call records:")
print(df.head())

# Display the total number of records created.
print("\nTotal number of records:", len(df))
