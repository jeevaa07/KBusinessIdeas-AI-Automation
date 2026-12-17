from ai_writer import generate_article
from blogger_client import publish_post

topic = input("Enter article topic: ")

print("Generating article...")

article = generate_article(topic)

print("Publishing to Blogger...")

title = topic

result = publish_post(
    title,
    article,
    ["Business", "Finance", "Online Business"]
)

print("Published successfully!")
print(result.get("url"))