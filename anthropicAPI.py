import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
model = "claude-sonnet-5-5"
system = "You help plan trips. Be friendly and concise."
conversation = []

for q in ["Where is the Arc de Triomphe?", "What should I see at the Louvre?"]:
    conversation.append({"role": "user", "content": q})
    reply = ""
    with client.messages.stream(
        model=model, max_tokens=500, system=system, messages=conversation
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
            reply += text
        usage = stream.get_final_message().usage
    print(f"\n[{usage.input_tokens} in, {usage.output_tokens} out]")
    conversation.append({"role": "assistant", "content": reply})