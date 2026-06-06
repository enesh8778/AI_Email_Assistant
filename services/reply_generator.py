from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="gpt2"
)

def generate_reply(email_text):
    prompt = f"""
    Generate a professional reply for this email:

    Email:
    {email_text}

    Reply:
    """

    result = generator(
        prompt,
        max_new_tokens=80,
        do_sample=True,
        temperature=0.7
    )

    generated_text = result[0]["generated_text"]

    reply = generated_text.split("Reply:")[-1].strip()

    return reply