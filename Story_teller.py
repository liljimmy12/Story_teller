from transformers import pipeline

# Load pre-trained text generation pipeline
generator = pipeline("text-generation", model="gpt2")

print("=== Interactive Story Generator ===")
print("Type your own continuation, or press ENTER to let GPT-2 generate.")

prompt = input("\nStarting prompt: ") or "It was a dark and stormy night."
story = prompt

for i in range(5):
    print(f"\n--- Round {i+1} ---")
    user_input = input("Your continuation (or press ENTER to auto-generate): ")

    if user_input.strip():  
        # User writes the next part
        continuation_text = story + " " + user_input
    else:
        # Model generates next part
        output = generator(
            story,
            num_return_sequences=1,
            max_length=len(generator.tokenizer.encode(story)) + 40,
            pad_token_id=generator.tokenizer.eos_token_id,
        )
        continuation_text = output[0]["generated_text"]
        print("\n[AI continuation added]\n")

    story = continuation_text
    print("Current story:")
    print(story)

print("\n=== Final Generated Story ===\n")
print(story)
