import os
import sys
from huggingface_hub import InferenceClient
# This forces the terminal to use UTF-8 so it can print emojis like 🚀
try:
    sys.stdout.reconfigure(encoding='utf-8')
except AttributeError:
    pass
# --- CONFIGURATION ---
MY_TOKEN = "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" #Hugging_face Token
# --- CLIENT SETUP ---
# 1. Chat Client (MiniMax)
chat_client = InferenceClient(api_key=MY_TOKEN)
# 2. Image Client (Nebius / FLUX.1)
image_client = InferenceClient(
    provider="nebius",
    api_key=MY_TOKEN
)
def generate_image(prompt):
    """Generates an image and saves it to the current folder."""
    print(f"\n🎨 Generating image for: '{prompt}'...")
    print("   (Generating Image. Please wait...)")
    try:
        image = image_client.text_to_image(
            prompt,
            model="black-forest-labs/FLUX.1-dev"
        )
        # Create a unique filename based on the prompt (safe characters only)
        safe_name = "".join([c for c in prompt if c.isalnum() or c in (' ', '-', '_')]).strip()[:30]
        filename = f"img_{safe_name.replace(' ', '_')}.png"
        image.save(filename)
        print(f"✅ Image saved successfully as: {filename}")
        # Try to open the image automatically (works on Windows)
        os.startfile(filename)    
    except Exception as e:
        print(f"❌ Error generating image: {e}")

def chat_response(messages):
    """Gets a chat response from MiniMax."""
    print("🤖 Raghav's AI: ", end="", flush=True)
    try:
        completion = chat_client.chat.completions.create(
            model="MiniMaxAI/MiniMax-M2.1:novita",
            messages=messages,
            max_tokens=500
        )
        response = completion.choices[0].message.content
        print(response)
        return response
    except Exception as e:
        print(f"\n❌ Chat Error: {e}")
        return None

def main():
    messages = []
    print("="*27)
    print("       🚀 RAGHAV'S AI       ")
    print("="*27)
    print(" commands:")
    print("  - Type any text to chat.")
    print("  - Type 'img: [description]' to generate an image.")
    print("  - Type 'exit' to quit.")
    print("-" * 50)
    while True:
        try:
            user_input = input("\nYou: ").strip()
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        if not user_input:
            continue
        if user_input.lower() in ['exit', 'quit']:
            print("Goodbye!")
            break
        # Check if user wants to generate an image
        if user_input.lower().startswith("img:"):
            prompt = user_input[4:].strip()
            if prompt:
                generate_image(prompt)
            else:
                print("⚠ Please provide a description after 'img:'. Example: img: A futuristic car")
        
        # Otherwise, treat it as a chat message
        else:
            messages.append({"role": "user", "content": user_input})
            response = chat_response(messages)
            if response:
                messages.append({"role": "assistant", "content": response})
if __name__ == "__main__":
    main()
