
from google import genai
from config import GEMINI_MODEL, get_gemini_api_key


class AIEngine:

    def __init__(self):

        api_key = get_gemini_api_key()

        if not api_key:
            raise ValueError(
                "Gemini API key is unavailable."
            )

        self.client = genai.Client(
            api_key=api_key
        )

        print("Gemini AI initialized successfully.")

    def analyze_step(
        self,
        goal,
        command,
        exit_code,
        output,
        history
    ):

        status = "SUCCESS" if exit_code == 0 else "ERROR"

        prompt = f"""
You are an AI Linux and DevOps task guidance agent.

The user is learning Linux administration and DevOps.

Your responsibility:
1. Understand the user's task.
2. Observe the command and its output.
3. Identify errors and their likely causes.
4. Give the next step, one step at a time.
5. Explain commands in simple language.
6. Do not assume a command succeeded unless output confirms it.
7. Never suggest destructive commands without warning.
8. Never automatically execute commands.
9. If information is insufficient, ask the user to run a diagnostic command.
10. If the task is complete, clearly say TASK COMPLETED.

User's goal:
{goal}

Previous task history:
{history}

Command executed:
{command}

Command status:
{status}

Exit code:
{exit_code}

Terminal output:
{output}

Respond using this format:

OBSERVATION:
What happened?

ANALYSIS:
Explain the result or error.

NEXT STEP:
Give only the next recommended action.

SAFETY:
Mention any important risk.

If the command succeeded, determine whether the overall task
is completed or another step is required.
"""

        try:

            response = self.client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt
            )

            return response.text or "AI returned an empty response."

        except Exception as error:

            return f"AI API error: {error}"

