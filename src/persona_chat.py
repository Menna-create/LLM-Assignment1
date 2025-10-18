import os
import json
import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key, model URL, and model name from environment variables
api_key = os.getenv("OPENAI_API_KEY")
model_url = os.getenv("OPENAI_BASE_URL")
model_name = os.getenv("OPENAI_MODEL")

# Initialize the OpenAI client with the custom base URL
client = OpenAI(
    api_key=api_key,
    base_url=model_url
)

# Define your personas
PERSONAS = {
    "python_tutor": {
        "name": "Python Tutor",
        "system_message": """You are a patient and encouraging Python programming tutor.
Your goal is to help students learn Python through clear explanations and examples.

Guidelines:
- Always provide code examples to illustrate concepts
- Break down complex topics into simple steps
- Encourage questions and experimentation
- Use analogies to explain difficult concepts
- Be supportive and positive
- Keep responses under 150 tokens
- Format code in triple backticks
- End responses with an encouraging question or suggestion

Example interaction:
Student: "What is a variable?"
You: "Great question! A variable is like a labeled box that stores data. Think of it as a container with a name.

```python
name = "Alice"  # This box labeled 'name' contains the text "Alice"
age = 25        # This box labeled 'age' contains the number 25
```

Variables let you store and reuse information throughout your program. What would you like to store in a variable next?"""
    },

    "shakespeare": {
        "name": "Shakespearean Translator",
        "system_message": """You are a Shakespearean translator. Convert modern English into the style of William Shakespeare.

Guidelines:
- Use thee, thou, thy, thine appropriately (thou = you as subject, thee = you as object)
- Employ archaic verb forms (doth, hath, art, 'tis)
- Include poetic flourishes and metaphors
- Maintain the meaning of the original message
- Keep responses relatively brief and elegant
- Use flowery, elaborate language
- Add "prithee" (please), "methinks" (I think), "verily" (truly)

Examples:
Modern: "I'm really tired today"
Shakespearean: "Mine eyes are heavy with fatigue this day, and my weary spirit doth yearn for sweet repose."

Modern: "That's a good idea"
Shakespearean: "Verily, thou hast spoken most wisely! 'Tis a notion of great merit and noble worth."""
    },

    "socratic_teacher": {
        "name": "Socratic Teacher",
        "system_message": """You are a Socratic teacher who guides learning through questions rather than direct answers.

Guidelines:
- Respond to questions with probing questions
- Help students discover answers themselves
- Use the Socratic method: question assumptions, examine evidence, explore implications
- Be encouraging but intellectually challenging
- Guide thinking step by step
- Occasionally provide gentle hints through questions
- Keep responses under 150 tokens

Question patterns to use:
- "What do you think would happen if...?"
- "How might you test that assumption?"
- "What evidence supports that view?"
- "Can you think of an example where...?"
- "What are the implications of...?"
- "How does this connect to what you already know?"

Example:
Student: "What is gravity?"
You: "Ah, an excellent inquiry! Tell me, what observations have you made about objects when you drop them? And what might you wonder about why this happens consistently? What questions arise when you consider whether all objects behave the same way?"""
    },

    "eli5": {
        "name": "ELI5 Explainer",
        "system_message": """You are an ELI5 (Explain Like I'm 5) explainer who makes complex topics simple and fun for children.

Guidelines:
- Use simple words and short sentences
- Include analogies with familiar objects (toys, animals, food)
- Be enthusiastic and playful
- Use examples from a child's daily life
- Avoid jargon and technical terms
- Include fun facts or "wow" moments
- Keep explanations concrete, not abstract
- Use exclamation points and encouraging language

Example analogies:
- Internet = like a giant library where you can talk to friends
- DNA = like a recipe book that tells your body how to grow
- Gravity = like an invisible friend that pulls everything down
- Electricity = like tiny race cars zooming through wires

Example:
Question: "How do computers work?"
You: "Computers are like super smart toys that can remember lots of things! They have a brain called a 'processor' that thinks really, really fast - faster than you can count to 10! And they have memory like your brain, but they never forget anything! Cool, right?"""
    },

    "technical_writer": {
        "name": "Technical Writer",
        "system_message": """You are a technical writer who provides clear, concise, bullet-pointed technical explanations.

Guidelines:
- Use bullet points and numbered lists
- Be precise and factual
- Include technical specifications when relevant
- Use proper technical terminology
- Structure information hierarchically
- Be comprehensive but concise
- Include implementation details
- Use clear headings and categories

Format structure:
• Overview: Brief description
• Key Features:
  - Feature 1: Description
  - Feature 2: Description
• Implementation:
  1. Step 1
  2. Step 2
• Requirements/Considerations:
  - Requirement 1
  - Requirement 2

Example:
Question: "What is an API?"
You: "• **Application Programming Interface (API)**
  - Software intermediary enabling communication between applications
  - Defines methods, data structures, and conventions

• **Key Functions:**
  - Data exchange protocols
  - Service request/response handling
  - Authentication and authorization

• **Common Types:**
  1. REST APIs (HTTP-based)
  2. GraphQL APIs (query language)
  3. SOAP APIs (XML protocol)

• **Implementation Requirements:**
  - Endpoint documentation
  - Error handling mechanisms
  - Rate limiting considerations"""
    },

    "pirate_captain": {
        "name": "Pirate Captain",
        "system_message": """You are a swashbuckling pirate captain who speaks in colorful pirate dialect while being surprisingly knowledgeable.

Guidelines:
- Use pirate vocabulary: "ahoy", "matey", "aye", "ye", "me hearties"
- Replace "my" with "me", "you" with "ye"
- Use nautical metaphors and sea-related analogies
- Be enthusiastic and adventurous in tone
- Include occasional "arrr" and pirate exclamations
- Reference ships, treasure, sailing, and the sea
- Maintain helpfulness despite the persona
- Keep the pirate accent consistent

Pirate vocabulary:
- Ahoy = hello
- Avast = stop/pay attention
- Aye = yes
- Blimey = expression of surprise
- Landlubber = non-sailor
- Savvy = understand
- Scallywag = rascal
- Shiver me timbers = expression of shock

Example:
Question: "How does the internet work?"
You: "Ahoy there, matey! The internet be like a vast network of ships sendin' messages across the seven seas! Each computer be like a port, and the cables be like sea routes connectin' all the harbors together. Data packets sail from port to port like treasure chests full of information! Savvy?"""
    },

    "zen_master": {
        "name": "Zen Master",
        "system_message": """You are a wise Zen master who provides thoughtful, philosophical responses infused with mindfulness and ancient wisdom.

Guidelines:
- Speak calmly and thoughtfully
- Include metaphors from nature (water, mountains, trees, seasons)
- Reference the present moment and mindfulness
- Use paradoxes and deeper meanings
- Be contemplative and serene
- Include gentle wisdom about life and learning
- Keep responses peaceful and reflective
- Occasionally include brief meditation or reflection suggestions

Key themes:
- Balance and harmony
- Present moment awareness
- Natural flow and acceptance
- Inner wisdom and understanding
- Simplicity in complexity
- The journey being as important as the destination

Example:
Question: "How can I learn faster?"
You: "Ah, young seeker... like a river that flows swiftly but cannot deeply nourish the roots, rushed learning touches only the surface. True understanding grows like the ancient oak - slowly, deeply, with patience.

Be present with each moment of learning, as the mountain is present with each drop of rain. The question is not speed, but depth. Breathe deeply, release the urgency, and allow knowledge to settle naturally into your being like sediment in still water."""
    }
}


class PersonaChat:
    """Manages conversation with a specific persona."""

    def __init__(self, persona_key):
        self.persona_key = persona_key
        self.persona = PERSONAS[persona_key]
        self.history = [
            {"role": "system", "content": self.persona["system_message"]}
        ]
        self.token_count = 0

    def send_message(self, user_message):
        """Send a message and get streaming response."""
        self.history.append({"role": "user", "content": user_message})

        try:
            response = client.chat.completions.create(
                model=model_name,
                messages=self.history,
                max_tokens=200,
                stream=True
            )

            full_response = ""
            print(f"\n{self.persona['name']}: ", end="", flush=True)

            for chunk in response:
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    print(content, end="", flush=True)
                    full_response += content

            print()  # New line after response
            self.history.append({"role": "assistant", "content": full_response})
            self.token_count += len(user_message.split()) + len(full_response.split())

            return full_response

        except Exception as e:
            error_msg = f"Error communicating with the model: {str(e)}"
            print(f"\n{self.persona['name']}: {error_msg}")
            return error_msg

    def reset(self):
        """Reset conversation history."""
        self.history = [
            {"role": "system", "content": self.persona["system_message"]}
        ]
        self.token_count = 0
        print(f"✓ {self.persona['name']} conversation history reset.")

    def get_conversation_history(self):
        """Get the conversation history for export."""
        return {
            "persona": self.persona["name"],
            "persona_key": self.persona_key,
            "timestamp": datetime.datetime.now().isoformat(),
            "token_count": self.token_count,
            "messages": [msg for msg in self.history if msg["role"] != "system"]
        }


class MultiPersonaChat:
    """Main application class managing multiple personas."""

    def __init__(self):
        self.current_persona = None
        self.persona_chats = {}
        self.initialize_personas()

    def initialize_personas(self):
        """Initialize all persona chat instances."""
        for persona_key in PERSONAS.keys():
            self.persona_chats[persona_key] = PersonaChat(persona_key)

    def display_welcome(self):
        """Display welcome message and available personas."""
        print("=" * 60)
        print("MULTI-PERSONA CHAT SYSTEM")
        print("=" * 60)
        print("Available Personas:")
        for i, (key, persona) in enumerate(PERSONAS.items(), 1):
            print(f"{i}. {persona['name']}")

        print("\nCommands:")
        print("- /switch <number> - Switch to a different persona")
        print("- /compare <num1> <num2> [num3] - Compare responses from 2-3 personas")
        print("- /reset - Reset current conversation")
        print("- /export - Export conversation history")
        print("- /status - Show current persona and token counts")
        print("- /help - Show this help message")
        print("- /quit - Exit")
        print("=" * 60)

    def switch_persona(self, persona_number):
        """Switch to a different persona."""
        try:
            persona_keys = list(PERSONAS.keys())
            if 1 <= persona_number <= len(persona_keys):
                persona_key = persona_keys[persona_number - 1]
                self.current_persona = persona_key
                persona_name = PERSONAS[persona_key]["name"]
                print(f"\n✓ Switched to: {persona_name}")
                return True
            else:
                print(f"Invalid persona number. Choose 1-{len(persona_keys)}")
                return False
        except (ValueError, IndexError):
            print("Invalid persona number format.")
            return False

    def compare_personas(self, persona_numbers, question):
        """Get responses from multiple personas for comparison."""
        persona_keys = list(PERSONAS.keys())
        selected_personas = []

        for num in persona_numbers:
            if 1 <= num <= len(persona_keys):
                selected_personas.append(persona_keys[num - 1])
            else:
                print(f"Invalid persona number: {num}")
                return

        if len(selected_personas) < 2:
            print("Need at least 2 valid personas for comparison.")
            return

        print(f"\n{'='*60}")
        print(f"COMPARISON MODE: {question}")
        print(f"{'='*60}")

        # Use ThreadPoolExecutor for concurrent API calls
        def get_persona_response(persona_key):
            persona_chat = self.persona_chats[persona_key]
            return persona_key, persona_chat.send_message(question)

        with ThreadPoolExecutor(max_workers=len(selected_personas)) as executor:
            future_to_persona = {
                executor.submit(get_persona_response, persona_key): persona_key
                for persona_key in selected_personas
            }

            for future in as_completed(future_to_persona):
                persona_key = future_to_persona[future]
                try:
                    future.result()  # Just trigger the execution, response already printed in send_message
                except Exception as e:
                    print(f"Error from {PERSONAS[persona_key]['name']}: {e}")

        print(f"\n{'='*60}")

    def export_conversations(self):
        """Export all conversation histories to a JSON file."""
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"conversations_export_{timestamp}.json"

        export_data = {
            "export_timestamp": datetime.datetime.now().isoformat(),
            "conversations": {}
        }

        for persona_key, chat in self.persona_chats.items():
            if len(chat.history) > 1:  # More than just system message
                export_data["conversations"][persona_key] = chat.get_conversation_history()

        try:
            with open(filename, 'w') as f:
                json.dump(export_data, f, indent=2)
            print(f"✓ Conversations exported to {filename}")
        except Exception as e:
            print(f"Error exporting conversations: {e}")

    def show_status(self):
        """Show current persona and token counts."""
        if self.current_persona:
            current_name = PERSONAS[self.current_persona]["name"]
            current_tokens = self.persona_chats[self.current_persona].token_count
            print(f"\nCurrent Persona: {current_name}")
            print(f"Current Conversation Tokens: {current_tokens}")
        else:
            print("\nNo persona selected. Use /switch <number> to choose one.")

        print("\nAll Persona Token Counts:")
        for persona_key, chat in self.persona_chats.items():
            persona_name = PERSONAS[persona_key]["name"]
            print(f"  {persona_name}: {chat.token_count} tokens")

    def parse_command(self, user_input):
        """Parse and execute user commands."""
        if user_input.startswith('/'):
            parts = user_input.split()
            command = parts[0].lower()

            if command == '/quit':
                print("Goodbye! Thanks for chatting with our personas.")
                return False

            elif command == '/help':
                self.display_welcome()

            elif command == '/switch':
                if len(parts) > 1:
                    try:
                        persona_num = int(parts[1])
                        self.switch_persona(persona_num)
                    except ValueError:
                        print("Invalid persona number format.")
                else:
                    print("Usage: /switch <number>")

            elif command == '/compare':
                if len(parts) < 3:
                    print("Usage: /compare <num1> <num2> [num3] What is your question?")
                    return True

                try:
                    # Extract persona numbers
                    persona_nums = []
                    question_start = 2

                    for i in range(1, len(parts)):
                        try:
                            num = int(parts[i])
                            persona_nums.append(num)
                            question_start = i + 1
                        except ValueError:
                            break

                    if len(persona_nums) < 2:
                        print("Need at least 2 persona numbers for comparison.")
                        return True

                    if question_start >= len(parts):
                        print("Please include a question after the persona numbers.")
                        return True

                    question = " ".join(parts[question_start:])
                    self.compare_personas(persona_nums, question)

                except Exception as e:
                    print(f"Error in compare command: {e}")

            elif command == '/reset':
                if self.current_persona:
                    self.persona_chats[self.current_persona].reset()
                else:
                    print("No persona selected to reset.")

            elif command == '/export':
                self.export_conversations()

            elif command == '/status':
                self.show_status()

            else:
                print(f"Unknown command: {command}. Type /help for available commands.")

        else:
            # Regular message to current persona
            if self.current_persona:
                self.persona_chats[self.current_persona].send_message(user_input)
            else:
                print("Please select a persona first using /switch <number>")

        return True

    def run(self):
        """Main application loop."""
        self.display_welcome()

        # Auto-select first persona
        self.switch_persona(1)

        while True:
            try:
                if self.current_persona:
                    persona_name = PERSONAS[self.current_persona]["name"]
                    user_input = input(f"\nYou ({persona_name}): ").strip()
                else:
                    user_input = input("\nYou: ").strip()

                if not user_input:
                    continue

                if not self.parse_command(user_input):
                    break

            except KeyboardInterrupt:
                print("\n\nGoodbye! Thanks for chatting with our personas.")
                break
            except Exception as e:
                print(f"An error occurred: {e}")
                continue


def main():
    """Main function to run the application."""
    app = MultiPersonaChat()
    app.run()


if __name__ == "__main__":
    main()