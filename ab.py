from huggingface_hub import InferenceClient


client = InferenceClient(
    model="mistralai/Mistral-7B-Instruct-v0.2",
    token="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"
)

def chat(message, history):
    response = client.chat_completion(
        messages=[{"role": "user", "content": message}],
        max_tokens=200
    )
    return response