import asyncio
from app.services.llm import generate_response


async def main():
    messages = [
        {
            "role": "user",
            "content": "Can you explain how to build a website using React?"
        }
    ]

    response = await generate_response(messages)
    print("Tomato AI:", response)


if __name__ == "__main__":
    asyncio.run(main())