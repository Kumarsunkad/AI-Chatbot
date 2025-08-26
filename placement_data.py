# placement_data.py

import random

placement_data = {
    "amazon": {
        "rounds": ["Aptitude", "Coding", "HR Interview"],
        "tips": "Focus on Data Structures and Algorithms. Practice coding daily."
    },
    "tcs": {
        "rounds": ["Written", "Technical", "HR"],
        "tips": "Revise core subjects and solve time-bound coding problems."
    },
    "infosys": {
        "rounds": ["Written", "Technical", "HR"],
        "tips": "Practice logic, programming, and communication skills."
    },
    "topics": {
        "dynamic programming": ["Explain DP with examples", "Solve DP problems on arrays"],
        "graphs": ["Practice BFS/DFS", "Try shortest path problems"]
    },
    "quotes": [
        "Consistency is key. Keep practicing! 💪",
        "Believe in yourself. You are capable of more than you think! 🌟",
        "Preparation today leads to success tomorrow!"
    ]
}

def get_company_info(company_name):
    company_name = company_name.lower()
    if company_name in placement_data:
        rounds = ", ".join(placement_data[company_name]["rounds"])
        tips = placement_data[company_name]["tips"]
        return f"{company_name.title()} Placement Rounds: {rounds}\nTip: {tips}"
    else:
        return f"Sorry, no data available for {company_name.title()}."

def get_topic_tip(topic):
    topic = topic.lower()
    if topic in placement_data["topics"]:
        return random.choice(placement_data["topics"][topic])
    else:
        return f"Sorry, no tips available for {topic.title()}."

def get_random_quote():
    return random.choice(placement_data["quotes"])
