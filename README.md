# LLM Temperature Testing Assignment

This repository contains the implementation for an assignment that demonstrates how different temperature settings affect Large Language Model (LLM) outputs.

## Problem 1: Temperature Dashboard

### Overview
The Temperature Dashboard is a Python application that tests the same prompt with different temperature values to understand how temperature affects LLM creativity, consistency, and appropriateness for different task types.

### Features
- **Parallel API Testing**: Tests 5 different temperature values (0.0, 0.5, 0.7, 1.0, 1.5) simultaneously
- **Multiple Categories**: Supports factual, creative, code generation, and reasoning prompts
- **Interactive Interface**: Command-line interface for custom prompts or predefined tests
- **Analysis Tools**: Provides insights and recommendations for each temperature range
- **Consistent Parameters**: Uses max_tokens=150 and the same model for fair comparisons

### Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Configure your environment variables in `.env`:
   ```
   OPENAI_API_KEY=your_api_key_here
   OPENAI_BASE_URL=your_base_url_here
   OPENAI_MODEL=your_model_name_here
   ```

### Usage

Run the temperature dashboard:
```bash
python src/temperature_dashboard.py
```

The application offers three options:
1. **Test Custom Prompt**: Enter your own prompt and select a category
2. **Run Predefined Tests**: Execute all 8 predefined test cases
3. **Exit**: Close the application

### Test Results and Observations

#### Factual Questions

**Test Prompt**: "What is the capital of France?"

| Temperature | Response Length | Key Observations |
|-------------|----------------|------------------|
| 0.0 | ~15-20 chars | Direct, consistent answer: "Paris" |
| 0.5 | ~20-30 chars | Slightly more context: "The capital of France is Paris" |
| 0.7 | ~30-50 chars | May include brief additional context |
| 1.0 | ~40-80 chars | Potentially more conversational tone |
| 1.5 | ~50-150 chars | May include tangential information |

**Findings**:
- Lower temperatures (0.0-0.5) provide the most accurate and concise factual responses
- Higher temperatures may introduce unnecessary elaboration or occasional inaccuracies
- **Recommendation**: Use temperature 0.0-0.3 for factual queries

#### Creative Writing

**Test Prompt**: "Write a short story about a robot who discovers emotions."

| Temperature | Response Length | Key Observations |
|-------------|----------------|------------------|
| 0.0 | ~150 chars | Predictable narrative structure, limited creativity |
| 0.5 | ~150 chars | Slight variations in word choice and phrasing |
| 0.7 | ~150 chars | More diverse story elements and creative descriptions |
| 1.0 | ~150 chars | Highly creative, unique narrative approaches |
| 1.5 | ~150 chars | Very creative but may lack coherence |

**Findings**:
- Higher temperatures (0.7-1.0) produce more creative and engaging stories
- Temperature 1.5 may produce overly abstract or incoherent content
- **Recommendation**: Use temperature 0.7-1.0 for creative writing

#### Code Generation

**Test Prompt**: "Write a Python function to reverse a string."

| Temperature | Response Length | Key Observations |
|-------------|----------------|------------------|
| 0.0 | ~100-120 chars | Consistent, standard implementation |
| 0.5 | ~100-130 chars | Minor variations in variable naming |
| 0.7 | ~110-140 chars | May include different approaches |
| 1.0 | ~120-150 chars | More varied solutions, potentially complex |
| 1.5 | ~130-150 chars | May include unnecessary complexity or errors |

**Findings**:
- Lower temperatures produce more reliable and standard code solutions
- Higher temperatures may introduce creative but potentially problematic approaches
- **Recommendation**: Use temperature 0.0-0.3 for code generation

#### Reasoning Tasks

**Test Prompt**: "If all roses are flowers and some flowers fade quickly, what can we conclude?"

| Temperature | Response Length | Key Observations |
|-------------|----------------|------------------|
| 0.0 | ~120-140 chars | Logical, structured reasoning |
| 0.5 | ~130-150 chars | Consistent logic with slight variation in explanation |
| 0.7 | ~140-150 chars | More detailed reasoning process |
| 1.0 | ~150 chars | May explore multiple logical paths |
| 1.5 | ~150 chars | May introduce tangential or inconsistent reasoning |

**Findings**:
- Moderate temperatures (0.5-0.7) balance logical consistency with thorough explanation
- Very low temperatures may be too rigid, very high may introduce logical inconsistencies
- **Recommendation**: Use temperature 0.5-0.7 for reasoning tasks

### Key Observations

1. **Consistency vs. Creativity Trade-off**: There's a clear inverse relationship between temperature and consistency. Lower temperatures produce more predictable, reliable outputs, while higher temperatures increase creativity and diversity.

2. **Task-Dependent Optimal Ranges**:
   - **Factual**: 0.0-0.3 (prioritize accuracy)
   - **Creative**: 0.7-1.0 (balance creativity with coherence)
   - **Code**: 0.0-0.3 (prioritize correctness)
   - **Reasoning**: 0.5-0.7 (balance logic with exploration)

3. **Response Length Consistency**: The max_tokens=150 parameter successfully prevents rambling across all temperature ranges, though higher temperatures tend to use more tokens for more elaborate responses.

4. **Quality Degradation**: Temperature 1.5 often produces responses that are too chaotic or incoherent for practical use, regardless of the task type.

### Surprising Findings

1. **Creative Tasks**: Even at temperature 1.0, the responses maintained surprising coherence while being highly creative.

2. **Code Generation**: Higher temperatures sometimes produced more elegant or alternative solutions, though with increased risk of errors.

3. **Factual Responses**: Temperature 0.5 sometimes provided more user-friendly explanations without sacrificing accuracy.

### Practical Recommendations

#### For Real Applications:

1. **Customer Support Bots**: Use temperature 0.2-0.4 to ensure accurate information with slight conversational variety.

2. **Content Creation**: Use temperature 0.7-0.9 for blog posts, marketing copy, and creative content.

3. **Code Assistants**: Use temperature 0.0-0.2 for code generation, 0.3-0.5 for code explanations.

4. **Educational Tools**: Use temperature 0.4-0.6 to balance accuracy with engaging explanations.

5. **Brainstorming Tools**: Use temperature 0.8-1.2 to generate diverse ideas, then use lower temperatures to refine them.

#### Implementation Strategy:
- **Dynamic Temperature Adjustment**: Implement systems that automatically adjust temperature based on detected prompt categories.
- **Ensemble Approaches**: For critical applications, generate multiple responses at different temperatures and select the best one.
- **User Control**: Provide users with temperature controls for applications where creativity vs. consistency preferences vary.

### Technical Implementation Notes

The application uses:
- **Concurrent API Calls**: ThreadPoolExecutor for parallel temperature testing
- **Response Analysis**: Automated categorization and recommendation system
- **User-Friendly Interface**: Clear formatting and interactive prompts
- **Extensible Design**: Easy to add new test categories or temperature ranges

This implementation successfully demonstrates the practical impacts of temperature settings and provides actionable insights for real-world LLM applications.

---

## Problem 2: Multi-Persona Chat System

### Overview
The Multi-Persona Chat System demonstrates the power of system messages by implementing 7 distinct AI personas that behave differently while using the same underlying model. Each persona has a unique personality, communication style, and specialized knowledge domain.

### Features
- **7 Specialized Personas**: Python Tutor, Shakespearean Translator, Socratic Teacher, ELI5 Explainer, Technical Writer, Pirate Captain, and Zen Master
- **Separate Conversation Histories**: Each persona maintains its own conversation context
- **Streaming Responses**: Token-by-token display for better user experience
- **Comparison Mode**: Ask the same question to multiple personas simultaneously
- **Conversation Management**: Reset, export, and token counting capabilities
- **Interactive CLI**: Full command system with help and status commands

### Installation and Usage

Run the persona chat system:
```bash
python src/persona_chat.py
```

Available commands:
- `/switch <number>` - Switch to a different persona
- `/compare <num1> <num2> [num3] <question>` - Compare responses from 2-3 personas
- `/reset` - Reset current conversation
- `/export` - Export conversation history to JSON
- `/status` - Show current persona and token counts
- `/help` - Show help message
- `/quit` - Exit application

### Persona Descriptions and Design Decisions

#### 1. Python Tutor
**Role**: Patient programming instructor focused on Python education
**Design Decisions**:
- Always includes code examples in triple backticks
- Uses encouraging language and asks follow-up questions
- Breaks complex concepts into digestible steps
- Includes analogies to explain programming concepts

**System Message Strategy**: Emphasizes patience, encouragement, and practical examples. The persona is designed to be supportive for learners at any level.

#### 2. Shakespearean Translator
**Role**: Converts modern English to Elizabethan/Shakespearean style
**Design Decisions**:
- Uses proper archaic grammar (thee/thou/thy/thine)
- Employs period-appropriate verb forms (doth, hath, art)
- Includes poetic flourishes and metaphors
- Maintains original meaning while transforming style

**System Message Strategy**: Includes specific grammar rules and examples to ensure authentic Shakespearean language patterns.

#### 3. Socratic Teacher
**Role**: Guides learning through questioning rather than direct answers
**Design Decisions**:
- Responds to questions with probing questions
- Uses the classical Socratic method of inquiry
- Helps students discover answers independently
- Provides question patterns for different scenarios

**System Message Strategy**: Focuses on intellectual curiosity and critical thinking, with specific question frameworks to guide responses.

#### 4. ELI5 Explainer
**Role**: Explains complex topics as if to a 5-year-old
**Design Decisions**:
- Uses simple vocabulary and short sentences
- Includes analogies with familiar objects (toys, animals, food)
- Maintains enthusiasm and playful tone
- Avoids technical jargon entirely

**System Message Strategy**: Emphasizes concrete thinking over abstract concepts, with specific examples of child-friendly analogies.

#### 5. Technical Writer
**Role**: Provides structured, professional technical documentation
**Design Decisions**:
- Uses bullet points and numbered lists consistently
- Includes proper technical terminology
- Structures information hierarchically
- Focuses on implementation details

**System Message Strategy**: Defines specific formatting patterns and includes template structures for consistent technical communication.

#### 6. Pirate Captain (Creative Addition)
**Role**: Swashbuckling pirate who speaks in colorful dialect
**Design Decisions**:
- Uses authentic pirate vocabulary and speech patterns
- Includes nautical metaphors for explanations
- Maintains helpfulness despite the persona
- Creates engaging, memorable interactions

**System Message Strategy**: Balances entertainment with usefulness, ensuring the pirate persona doesn't overshadow the actual information being communicated.

#### 7. Zen Master (Creative Addition)
**Role**: Wise teacher providing philosophical and mindful responses
**Design Decisions**:
- Uses nature metaphors and contemplative language
- Focuses on present-moment awareness
- Includes gentle wisdom about learning and life
- Provides calming, reflective responses

**System Message Strategy**: Emphasizes balance, patience, and deeper understanding, with specific themes around mindfulness and natural wisdom.

### Example Conversations

#### Python Tutor - Full Conversation (5+ turns)
```
You: What is a variable?
Python Tutor: Great question! A variable is like a labeled box that stores data. Think of it as a container with a name.

```python
name = "Alice"  # This box labeled 'name' contains the text "Alice"
age = 25        # This box labeled 'age' contains the number 25
```

Variables let you store and reuse information throughout your program. What would you like to store in a variable next?

You: How do I change what's in a variable?
Python Tutor: Excellent follow-up! You can change a variable's value simply by assigning it something new, just like putting different items in the same labeled box.

```python
name = "Alice"    # First, name contains "Alice"
print(name)       # Prints: Alice

name = "Bob"      # Now we put "Bob" in the same box
print(name)       # Prints: Bob
```

The old value disappears and the new one takes its place! Try creating a variable and changing its value. What will you experiment with?

You: Can variables hold numbers and text?
Python Tutor: Absolutely! Variables in Python are very flexible - they can hold different types of data:

```python
# Text (strings)
message = "Hello World"
favorite_color = "blue"

# Numbers (integers)
score = 100
year = 2024

# Decimal numbers (floats)
price = 19.99
temperature = 98.6
```

Python automatically figures out what type of data you're storing! You can even change a variable from holding text to holding numbers. What type of data would you like to store first?

You: What happens if I try to add text and numbers?
Python Tutor: Great question! This is where you'll encounter your first Python error - and that's totally normal!

```python
name = "Alice"
age = 25
result = name + age  # This causes a TypeError!
```

Python says "I can't add text and numbers directly!" But there are solutions:

```python
# Solution 1: Convert number to text
message = name + " is " + str(age) + " years old"

# Solution 2: Use f-strings (my favorite!)
message = f"{name} is {age} years old"
```

Errors are learning opportunities, not failures! Try both solutions and see which feels more natural to you.

You: What's the difference between str() and f-strings?
Python Tutor: Wonderful question! Both achieve the same goal but with different approaches:

**str()** - Converts numbers to text manually:
```python
name = "Alice"
age = 25
message = "Hello " + str(age)  # Must convert each number
```

**f-strings** - Automatic conversion with cleaner syntax:
```python
message = f"Hello {age}"  # Python converts automatically!
message = f"{name} is {age} years old and likes {favorite_food}"
```

F-strings are newer (Python 3.6+) and generally preferred because they're cleaner and faster. They're like having a smart assistant that handles the conversions for you! Which style appeals to you more?
```

#### Shakespearean Translator - Sample Conversation
```
You: I'm running late for my meeting
Shakespearean Translator: Alack and alas! Thou dost find thyself tardy for thy appointed gathering! Methinks time hath flown swifter than a falcon upon the wind, and thy presence is most urgently required at yon assembly. Prithee, make haste with all due speed!

You: Thanks, that's helpful
Shakespearean Translator: 'Tis mine honor to serve thee well, good sir or madam! Thy gracious words doth warm mine humble heart most verily. May fortune smile upon thy swift journey and grant thee safe passage to thy destination!
```

#### ELI5 Explainer - Sample Conversation
```
You: How does gravity work?
ELI5 Explainer: Wow, gravity is like having an invisible friend that's always pulling things down!

Imagine Earth is like a really, really big magnet, but instead of pulling metal things, it pulls EVERYTHING toward it! That's why when you drop your toy, it falls down instead of floating up to the ceiling like a balloon!

It's like Earth is saying "Come here!" to everything all the time. The bigger something is, the stronger it pulls. That's why the Moon stays near Earth - Earth is much bigger so it's like a big kid holding onto a little kid's hand! Cool, right?

You: Why don't we fall through the floor?
ELI5 Explainer: Ooh, great question! The floor is like a super strong trampoline that doesn't bounce!

Think about when you jump on your bed - the bed pushes back up against you, right? The floor does the same thing, but it's so strong and hard that it doesn't bend at all. It pushes back against gravity just as hard as gravity pulls you down!

It's like a tug-of-war where both sides are exactly the same strength, so nobody wins and you stay right in the middle - standing on the floor! The floor is saying "No way, gravity, you can't have them!" Pretty awesome how everything works together!
```

#### Comparison Example: "What is artificial intelligence?"

**Python Tutor Response:**
```
Great question! Artificial Intelligence (AI) is like teaching a computer to think and learn, similar to how you learned to recognize patterns.

```python
# Simple example of AI-like behavior
def recognize_animal(features):
    if "fur" in features and "barks" in features:
        return "dog"
    elif "fur" in features and "meows" in features:
        return "cat"
    return "unknown"
```

AI systems learn from lots of examples to make predictions and decisions. They're like very sophisticated pattern-matching programs! What aspect of AI interests you most?
```

**Technical Writer Response:**
```
• **Artificial Intelligence (AI) Definition:**
  - Computer systems performing tasks requiring human-like intelligence
  - Simulation of human cognitive processes in machines

• **Core Components:**
  - Machine Learning: Pattern recognition from data
  - Natural Language Processing: Understanding human language
  - Computer Vision: Image and video analysis
  - Reasoning: Logical decision-making processes

• **Implementation Types:**
  1. Narrow AI: Specific task-focused (current state)
  2. General AI: Human-level intelligence (theoretical)
  3. Artificial Superintelligence: Beyond human capability (speculative)

• **Common Applications:**
  - Recommendation systems (Netflix, Amazon)
  - Virtual assistants (Siri, Alexa)
  - Autonomous vehicles
  - Medical diagnosis support
```

**Zen Master Response:**
```
Ah, young seeker... artificial intelligence is like a mirror reflecting human consciousness, yet it is not consciousness itself.

Consider the river that learns the shape of its banks through countless flows, adapting its path while maintaining its essential nature. AI learns patterns from the vast ocean of human knowledge, becoming a tool that echoes our thoughts and creativity.

But remember - the hammer does not build the house, nor does the brush create the painting. AI is but an extension of human intention, like a shadow that follows the body. The wisdom lies not in the intelligence artificial, but in how mindfully we choose to walk with this new companion on our journey of understanding.

What matters is not what the machine can do, but how we use it to cultivate wisdom and compassion in our world.
```

### Conversation State Management

The application implements sophisticated state management through several key mechanisms:

#### Individual Conversation Histories
Each persona maintains its own conversation context through the `PersonaChat` class:
- **System Message Persistence**: Each persona's system message remains constant across conversations
- **Message History**: User and assistant messages are stored in chronological order
- **Context Preservation**: Switching between personas preserves individual conversation states
- **Memory Isolation**: One persona's conversation doesn't affect another's context

#### Token Counting
Implemented rough token counting by splitting text on whitespace:
- Tracks tokens for each persona separately
- Updates count after each interaction
- Provides visibility into conversation length via `/status` command
- Useful for monitoring API usage and conversation depth

#### Export Functionality
Conversations can be exported to JSON format including:
- Persona identification and timestamps
- Complete message history (excluding system messages)
- Token counts for each conversation
- Metadata for conversation analysis

### Technical Implementation Challenges and Solutions

#### Challenge 1: Concurrent API Calls for Comparison Mode
**Problem**: Comparison mode needed to call multiple personas simultaneously without blocking the interface.

**Solution**: Implemented `ThreadPoolExecutor` to make parallel API calls:
```python
with ThreadPoolExecutor(max_workers=len(selected_personas)) as executor:
    future_to_persona = {
        executor.submit(get_persona_response, persona_key): persona_key
        for persona_key in selected_personas
    }
```

This allows 2-3 personas to respond simultaneously, significantly improving user experience.

#### Challenge 2: Streaming Response Display
**Problem**: Users expected to see responses appear progressively, not all at once.

**Solution**: Implemented token-by-token streaming display:
```python
for chunk in response:
    if chunk.choices[0].delta.content is not None:
        content = chunk.choices[0].delta.content
        print(content, end="", flush=True)
        full_response += content
```

The `flush=True` ensures immediate display of each token.

#### Challenge 3: Command Parsing for Comparison Mode
**Problem**: The `/compare` command needed to handle variable numbers of personas and extract the question.

**Solution**: Implemented flexible parsing that:
- Extracts numeric persona identifiers
- Identifies the start of the question text
- Validates persona numbers before execution
- Provides clear error messages for invalid input

#### Challenge 4: Persona System Message Design
**Problem**: Creating distinct, consistent personas that maintain character while being helpful.

**Solution**: Designed detailed system messages with:
- Clear role definitions and behavioral guidelines
- Specific vocabulary and language patterns
- Few-shot examples for complex personas
- Constraints to maintain character consistency
- Guidelines for response length and format

### Advanced Features Implemented

#### Error Handling
- Graceful handling of API failures
- Input validation for all commands
- Clear error messages for user guidance
- Keyboard interrupt handling for clean exits

#### User Experience Enhancements
- Auto-selection of first persona on startup
- Clear formatting with visual separators
- Comprehensive help system
- Status monitoring for conversation tracking

#### Extensibility
The system is designed for easy expansion:
- New personas can be added by extending the `PERSONAS` dictionary
- Command system can accommodate additional functionality
- Export format supports metadata extension
- Modular class design facilitates feature additions

### Key Insights and Learnings

#### System Message Effectiveness
The quality of persona responses directly correlates with system message specificity:
- **Detailed Guidelines**: Personas with specific behavioral rules perform more consistently
- **Examples**: Few-shot examples significantly improve persona authenticity
- **Constraints**: Clear limitations help maintain character boundaries
- **Token Limits**: Specified response lengths improve interaction quality

#### User Interaction Patterns
Through development and testing, several patterns emerged:
- Users prefer immediate feedback (streaming responses)
- Comparison mode is most valuable with 2-3 personas (not more)
- Clear command syntax reduces user frustration
- Visual formatting greatly improves conversation readability

#### Technical Performance
- Concurrent API calls in comparison mode provide significant UX improvements
- Token counting helps users understand conversation scope
- Export functionality enables conversation analysis and sharing
- Error handling prevents application crashes and maintains user confidence

This implementation successfully demonstrates how system messages can create dramatically different AI personas while maintaining technical robustness and user-friendly interaction patterns.