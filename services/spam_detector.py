from transformers import pipeline

classifier = pipeline(
    "text-classification",
    model="mrm8488/bert-tiny-finetuned-sms-spam-detection"
)

def detect_spam(email_text):

    result = classifier(email_text)

    label = result[0]['label']
    score = result[0]['score']

    return {
        "label": label,
        "score": round(score, 2)
    }