import google.generativeai as genai
import PIL.Image
import os
import argparse
import json
from dotenv import load_dotenv

# --- Helper function to display colored text in the terminal ---
def print_colored(text, color_code):
    """Prints text in a specified color."""
    print(f"\033[{color_code}m{text}\033[0m")

# --- Helper to clean markdown code block formatting ---
def extract_json_from_text(text):
    """
    Removes markdown code block formatting if present.
    """
    if text.startswith("```"):
        lines = text.splitlines()
        return "\n".join(lines[1:-1])
    return text

def generate_post_content(image_path: str, api_key: str):
    """
    Analyzes an image using the Gemini API and generates a social media post.

    Args:
        image_path: The file path to the image.
        api_key: Your Google AI API key.
    """
    # --- Configure the Gemini API ---
    try:
        genai.configure(api_key=api_key)
    except Exception as e:
        print_colored(f"Error configuring the API. Please ensure your API key is valid. Details: {e}", "91") # Red
        return

    # --- Load the image ---
    try:
        print_colored(f"\nProcessing image: {image_path}", "96") # Cyan
        img = PIL.Image.open(image_path)
    except FileNotFoundError:
        print_colored(f"Error: The file '{image_path}' was not found.", "91") # Red
        return
    except Exception as e:
        print_colored(f"Error opening or processing the image file. Details: {e}", "91") # Red
        return

    # --- Set up the model configuration ---
    generation_config = {
        "temperature": 0.4,
        "top_p": 1,
        "top_k": 32,
        "max_output_tokens": 4096,
    }
    
    # --- Initialize the Gemini Pro Vision model ---
    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        generation_config=generation_config,
    )

    # --- Strict prompt enforcing flat JSON format without markdown ---
    prompt = """
You are a helpful AI that generates social media content in structured JSON format.

Analyze this image and generate:
- A catchy and engaging caption relevant to the image.
- 5-7 relevant hashtags (only the keywords without '#' symbol).
- 3-5 suitable emojis.

Return your response strictly as raw JSON without any markdown code block, triple backticks, or language identifiers. Do NOT include ```json or ``` in your response. Only return the JSON object in this format:

{
  "caption": "<your caption here>",
  "hashtags": ["tag1", "tag2", "tag3", "tag4", "tag5"],
  "emojis": ["emoji1", "emoji2", "emoji3"]
}
IMPORTANT: Do NOT include markdown formatting, triple backticks, or 'json' labels. Return ONLY the raw JSON object.
"""

    try:
        print_colored("Generating content with AI...", "93") # Yellow
        response = model.generate_content([prompt, img])

        # --- Print raw response for debugging ---
        # print_colored("\nRaw Response:\n", "95")
        # print(response.text)

        # --- Parse the JSON output with cleaning ---
        try:
            clean_text = extract_json_from_text(response.text)
            result_json = json.loads(clean_text)
        except json.JSONDecodeError:
            print_colored("The response was not valid JSON. Adjust your prompt instructions to enforce strict JSON format.", "91")
            return

        # --- Extract data with fallback for nested keys ---
        if 'caption' in result_json:
            caption = result_json['caption']
            hashtags = result_json.get('hashtags', [])
            emojis = result_json.get('emojis', [])
        elif 'socialMediaPost' in result_json:
            post = result_json['socialMediaPost']
            caption = post.get('caption', 'No caption generated.')
            hashtags = post.get('hashtags', [])
            emojis = post.get('emojis', [])
        else:
            print_colored("No valid keys found in response.", "91")
            return

        # --- Display the generated content ---
        print_colored("\n--- Generated Social Media Post ---", "92") # Green

        # Caption
        print_colored("\n✨ Caption:", "96")
        print(caption)

        # Hashtags
        print_colored("\n🔗 Hashtags:", "96")
        if hashtags:
            print(" ".join([f"#{tag.lstrip('#')}" for tag in hashtags]))
        else:
            print("No hashtags generated.")

        # Emojis
        print_colored("\n😊 Emojis:", "96")
        if emojis:
            print(" ".join(emojis))
        else:
            print("No emojis generated.")

        print_colored("\n------------------------------------", "92") # Green

    except Exception as e:
        print_colored(f"\nAn error occurred during API call: {e}", "91")
        print_colored("This could be due to an invalid API key, network issues, or content safety policies.", "91")


def main():
    """
    Main function to parse arguments and run the generator.
    """
    # --- Load API Key from .env file ---
    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        print_colored("Error: GOOGLE_API_KEY not found.", "91")
        print_colored("Please create a '.env' file in the same directory as this script and add your key:", "93")
        print_colored("GOOGLE_API_KEY='your_api_key_here'", "93")
        return

    # --- Set up command-line argument parsing ---
    parser = argparse.ArgumentParser(description="Generate social media content from an image.")
    parser.add_argument("image_path", type=str, help="The path to the input image file.")
    args = parser.parse_args()

    generate_post_content(args.image_path, api_key)


if __name__ == "__main__":
    main()
