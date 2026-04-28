import asyncio
from google.genai import types
from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

agent = LlmAgent(
    name="TestAgent",
    model="gemini-2.0-flash",
    instruction="Be helpful and concise."
)

session_service = InMemorySessionService()

runner = Runner(
    app_name="my_first_adk_app",
    agent=agent,
    session_service=session_service
)

async def main():
    # Create session first
    await session_service.create_session(
        app_name="my_first_adk_app",
        user_id="user1",
        session_id="session1"
    )

    message = types.Content(
        role="user",
        parts=[types.Part(text="Hello")]
    )

    async for event in runner.run_async(
        user_id="user1",
        session_id="session1",
        new_message=message
    ):
        print(event)

asyncio.run(main())