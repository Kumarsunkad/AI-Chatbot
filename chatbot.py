# chatbot.py
import random
import textwrap
import wikipedia

# Friendly greetings and small talk
greetings = [
    "Hey there! 😄 How's your day going?",
    "Hello! I'm here to chat with you. What's up?",
    "Hi! Hope you're having a good day. 😊",
    "Hey! Let's talk. Type 'bot <your question>' for info."
]

farewells = [
    "Bye! It was nice chatting with you. 👋",
    "See you later! Stay awesome! 😎",
    "Goodbye! Have a great day ahead! 🌟"
]

small_talk_responses = {
    "how are you": ["I'm just a bot, but I'm feeling great! 😁", "Doing fantastic! How about you?"],
    "what's your name": ["You can call me FriendlyBot! 🤖", "I'm FriendlyBot, nice to meet you!"],
    "hello": ["Hi there! 😄", "Hello! How are you doing?"],
    "hi": ["Hey! 😃", "Hi! How's it going?"]
}

def format_paragraphs(text, width=80):
    """Split long text into multiple readable paragraphs of max ~3-4 lines"""
    lines = textwrap.wrap(text, width=width)
    paragraphs = []
    chunk = []
    for i, line in enumerate(lines, 1):
        chunk.append(line)
        if i % 3 == 0:
            paragraphs.append(" ".join(chunk))
            chunk = []
    if chunk:
        paragraphs.append(" ".join(chunk))
    return "\n\n".join(paragraphs)

def get_response(user_input):
    user_input = user_input.strip().lower()

    # Farewell
    if any(f in user_input for f in ["bye", "goodbye", "see you"]):
        return random.choice(farewells)

    # Factual info mode
    if user_input.startswith("bot "):
        query = user_input[4:].strip()
        answer_text = ""

        # Try Wikipedia first
        try:
            summary = wikipedia.summary(query, sentences=5)
            # Avoid irrelevant results
            if query.lower() not in summary.lower():
                summary = "Sorry, I couldn't find an exact answer. Please refine your question."
            answer_text = format_paragraphs(summary, width=80)
        except:
            answer_text = "Sorry, I couldn't find information on that topic."

        # Google search for extra resources
        try:
            from googlesearch import search
            results = list(search(query, num_results=3))
            clean_results = [url for url in results if url.startswith("http")]
            if clean_results:
                links_text = "\n\n🔗 Check these websites for more info:\n"
                for i, url in enumerate(clean_results, 1):
                    links_text += f'<a href="{url}" target="_blank">{i}. {url}</a><br>'
                answer_text += "\n\n" + links_text
        except Exception as e:
            answer_text += f"\n\nSorry, I couldn't fetch extra links. ({str(e)})"

        # Friendly continuation prompt
        answer_text += "\n\nYou can continue chatting or type 'bot <your question>' for more info."
        return answer_text

    # Small talk / greetings
    for key in small_talk_responses:
        if key in user_input:
            return random.choice(small_talk_responses[key])

    if any(greet in user_input for greet in ["hello", "hi", "hey"]):
        return random.choice(greetings)

    # Default friendly response
    return ("😄 I'm here to chat! You can ask me anything casually.\n"
            "If you want factual information, type 'bot' followed by your question.")
