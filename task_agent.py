
from app.observer import execute_command
from app.ai_engine import AIEngine
from app.task_manager import (
    initialize_database,
    save_step,
    get_history
)


def main():

    print("=" * 55)
    print("       AI TASK GUIDANCE AGENT")
    print("=" * 55)

    goal = input("\nWhat task do you want to perform? ")

    if not goal.strip():
        print("Task cannot be empty.")
        return

    initialize_database()

    try:
        ai = AIEngine()
    except ValueError as error:
        print(error)
        return

    print("\nTask started:", goal)
    print("\nEnter Linux commands to execute.")
    print("Type 'exit' to stop.")
    print("Type 'done' when your task is completed.")

    while True:

        command = input("\n[Task Agent] $ ").strip()

        if not command:
            continue

        if command.lower() == "exit":
            print("Task stopped.")
            break

        if command.lower() == "done":
            print("Task marked as completed by user.")
            break

        print("\nObserving command...")

        exit_code, output = execute_command(command)

        print("\n--- COMMAND OUTPUT ---")

        if output:
            print(output)

        print("Exit code:", exit_code)

        save_step(
            goal,
            command,
            exit_code,
            output
        )

        history = get_history(goal)

        print("\n--- AI TASK ANALYSIS ---")

        guidance = ai.analyze_step(
            goal=goal,
            command=command,
            exit_code=exit_code,
            output=output,
            history=history
        )

        print(guidance)

        print("\n" + "-" * 55)


if __name__ == "__main__":
    main()

