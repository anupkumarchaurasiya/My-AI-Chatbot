
def prepare_chat_history(messages):
    """
    Convert Streamlit chat messages into Gemini conversation format.
    """

    history = [
        {
            "role": "user" if message["role"] == "user" else "model",
            "parts": [{"text": message["content"]}]
        }
        for message in messages
    ]

    return history



def stream_answer(client, history, model):
    """
    Send the conversation to Gemini and yield response chunks.
    """

    response_stream = client.models.generate_content_stream(
        model=model,
        contents=history,
        config={
            "max_output_tokens": 512,
            "temperature": 0.7
        }
    )

    for chunk in response_stream:
        if chunk.text:
            yield chunk.text