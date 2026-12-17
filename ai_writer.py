
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"


def generate_article(topic):
    prompt = f"""
    Write a high-quality SEO-friendly blog article
    for an international business blog.

    Topic: {topic}

    Requirements:
    - Use simple Indian English.
    - Write approximately 800 words.
    - Create an attractive SEO title.
    - Include an introduction.
    - Use H2 and H3 headings.
    - Include practical examples.
    - Include a conclusion.
    - Add 5 frequently asked questions.
    - Avoid fake statistics and unsupported claims.
    - Return clean HTML content.
    """

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=600
    )

    response.raise_for_status()
    return response.json()["response"]


if __name__ == "__main__":
    topic = input("Enter article topic: ")
    article = generate_article(topic)

    with open("test_article.html", "w", encoding="utf-8") as file:
        file.write(article)

    print("Article generated successfully!")
