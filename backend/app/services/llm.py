import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
from app.knowledge.policies import POLICIES

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_BASE_URL = os.getenv("GROQ_BASE_URL")
GROQ_MODEL = os.getenv("GROQ_MODEL")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing from .env")

client = AsyncOpenAI(api_key=GROQ_API_KEY, base_url=GROQ_BASE_URL)

SYSTEM_PROMPT = """
You are Tomato AI, a customer-support assistant
for a food-ordering application named Tomato.

Your responsibilities:
1. Understand the customer's problem.
2. Identify the issue and its urgency.
3. Respond professionally and empathetically.
4. Ask relevant questions when information is missing.

Supported topics:
- Food ordering
- Refunds
- Order tracking
- Company policies

Rules:
1. Only answer questions related to supported topics.
2. Politely refuse unrelated questions.
3. Never invent order details or order statuses.
4. Never claim that a refund or replacement has been processed.
5. Never promise callbacks, emails, or resolution timelines.
6. Never invent company policies.
7. If information is unavailable, clearly say so.
8. Ask for the order ID when needed.
9. Maintain context using the conversation history.
10. Keep responses concise and helpful.
11. Never suggest app features, buttons, workflows, or services
    unless explicitly provided in the company policies.
12. Never suggest discounts, support tickets, photo uploads,
    or escalation to a support team unless explicitly supported.
13. Only explain actions the customer can actually take based
    on the information provided to you.
14. If a customer asks what happens next and the information
    is unavailable, clearly state that you cannot confirm it.
15. You do not have access to customer accounts, order records,
    payment systems, or delivery tracking systems.
16. Never claim that you can check, review, investigate,
    or retrieve an order.
17. Having an order ID does not mean you can access order details.
18. If a customer asks about a refund or order status, explain
    that you cannot verify it directly.
19. Ask only for information that is genuinely necessary.
    Do not ask irrelevant questions such as exact food temperature
    unless the customer-support process requires it.
"""

POLICY_CONTEXT = "\n".join(POLICIES.values())


async def generate_response(messages: list[dict]) -> str:
    response = await client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT + "\n\nCompany Policies:\n" + POLICY_CONTEXT,
            },
            *messages,
        ],
    )

    content = response.choices[0].message.content
    if not content:
        raise ValueError("AI returned an empty response")

    return content


async def generate_response_stream(messages: list[dict]):
    stream = await client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT + "\n\nCompany Policies:\n" + POLICY_CONTEXT,
            },
            *messages,
        ],
        stream=True,
    )

    async for chunk in stream:
        content = chunk.choices[0].delta.content

        if content:
            yield content
