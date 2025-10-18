import os
import concurrent.futures
from typing import Dict, List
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


def test_temperature(prompt: str, temperatures: List[float] = [0.0, 0.5, 0.7, 1.0, 1.5]) -> Dict[float, str]:
    """
    Test the same prompt with different temperature values.

    Args:
        prompt: The user prompt to test
        temperatures: List of temperature values to test

    Returns:
        Dictionary mapping temperature to response
    """
    results = {}

    def make_api_call(temp):
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=temp,
            max_tokens=150  # Prevent rambling
        )
        return temp, response.choices[0].message.content

    # Use ThreadPoolExecutor for parallel API calls
    with concurrent.futures.ThreadPoolExecutor() as executor:
        future_to_temp = {executor.submit(make_api_call, temp): temp for temp in temperatures}
        for future in concurrent.futures.as_completed(future_to_temp):
            temp, response = future.result()
            results[temp] = response

    return results


def get_response_length(text: str) -> int:
    """Get the length of response in characters."""
    return len(text)


def analyze_results(results: Dict[float, str], category: str) -> Dict:
    """
    Analyze the results to provide insights about temperature effects.

    Args:
        results: Dictionary mapping temperature to response
        category: The category of the prompt (factual, creative, code, reasoning)

    Returns:
        Dictionary containing analysis results
    """
    analysis = {
        'category': category,
        'response_lengths': {temp: get_response_length(response) for temp, response in results.items()},
        'observations': []
    }

 

    if category == 'factual':
        analysis['observations'].append("Lower temperatures (0.0-0.5) should provide more consistent, factual answers")
        analysis['recommended_temp'] = "0.0 - 0.5"
    elif category == 'creative':
        analysis['observations'].append("Higher temperatures (0.7-1.5) should provide more creative and diverse outputs")
        analysis['recommended_temp'] = "0.7 - 1.0"
    elif category == 'code':
        analysis['observations'].append("Lower temperatures (0.0-0.5) should provide more reliable, syntactically correct code")
        analysis['recommended_temp'] = "0.0 - 0.5"
    elif category == 'reasoning':
        analysis['observations'].append("Moderate temperatures (0.5-0.7) balance logical consistency with analytical depth")
        analysis['recommended_temp'] = "0.5 - 0.7"

    return analysis


def display_results(prompt: str, results: Dict[float, str], analysis: Dict):
    """Display the results in a clear, formatted manner."""
    print("\n" + "="*80)
    print(f"TEMPERATURE TESTING RESULTS")
    print("="*80)
    print(f"Original Prompt: {prompt}")
    print(f"Category: {analysis['category']}")
    print("-"*80)

    for temp in sorted(results.keys()):
        response = results[temp]
        length = analysis['response_lengths'][temp]
        print(f"\nTemperature: {temp}")
        print(f"Response Length: {length} characters")
        print(f"Response: {response}")
        print("-"*40)

    print(f"\nANALYSIS:")
    print(f"Recommended Temperature Range: {analysis['recommended_temp']}")
    for observation in analysis['observations']:
        print(f"• {observation}")
    print("="*80)


def get_predefined_prompts() -> Dict[str, Dict[str, str]]:
    """Return predefined test prompts for each category."""
    return {
        '1': {
            'prompt': "What is the capital of France?",
            'category': 'factual'
        },
        '2': {
            'prompt': "Write a short story about a robot who discovers emotions.",
            'category': 'creative'
        },
        '3': {
            'prompt': "Write a Python function to reverse a string.",
            'category': 'code'
        },
        '4': {
            'prompt': "If all roses are flowers and some flowers fade quickly, what can we conclude?",
            'category': 'reasoning'
        },
        '5': {
            'prompt': "What are the main causes of climate change?",
            'category': 'factual'
        },
        '6': {
            'prompt': "Describe a world where gravity works backwards.",
            'category': 'creative'
        },
        '7': {
            'prompt': "Write a JavaScript function to find the largest number in an array.",
            'category': 'code'
        },
        '8': {
            'prompt': "A farmer has chickens and cows. If there are 30 heads and 100 legs, how many chickens and cows are there?",
            'category': 'reasoning'
        }
    }


def run_predefined_tests():
    """Run all predefined tests and display results."""
    prompts = get_predefined_prompts()

    print("Running predefined tests for all categories...")

    for test_id, test_data in prompts.items():
        prompt = test_data['prompt']
        category = test_data['category']

        print(f"\nRunning Test {test_id}: {category.upper()} category")
        results = test_temperature(prompt)
        analysis = analyze_results(results, category)
        display_results(prompt, results, analysis)

        input("\nPress Enter to continue to next test...")




def main():
    """Main function to run the temperature dashboard."""
    print("Welcome to the Temperature Testing Dashboard!")
    print("This tool demonstrates how different temperature settings affect LLM outputs.")

    while True:
        print("\nOptions:")
        print("1. Test custom prompt")
        print("2. Run predefined tests")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == '1':
            # Custom prompt testing
            prompt = input("\nEnter your prompt: ").strip()
            if not prompt:
                print("Prompt cannot be empty!")
                continue

            print("\nSelect category:")
            print("1. Factual")
            print("2. Creative")
            print("3. Code")
            print("4. Reasoning")

            category_choice = input("Enter category (1-4): ").strip()
            categories = {'1': 'factual', '2': 'creative', '3': 'code', '4': 'reasoning'}

            if category_choice not in categories:
                print("Invalid category choice!")
                continue

            category = categories[category_choice]

            print(f"\nTesting prompt with all temperature values...")
            results = test_temperature(prompt)
            analysis = analyze_results(results, category)
            display_results(prompt, results, analysis)

        elif choice == '2':
            # Predefined tests
            run_predefined_tests()

        elif choice == '3':
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()