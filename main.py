import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("In my defense, I held through a hundred drizzles — nobody told me the storm had been saving up all its wind for one gust with my name on it.")
