from transformers import pipeline

summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn",
    framework="pt"
)

def summarize_email(email_text):
    result = summarizer(
        email_text,
        max_length=60,
        min_length=15,
        do_sample=False
    )

    return result[0]["summary_text"]