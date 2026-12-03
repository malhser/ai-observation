
import subprocess


def execute_command(command):

    try:
        result = subprocess.run(
            command,
            shell=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=120
        )

        return result.returncode, result.stdout

    except subprocess.TimeoutExpired:
        return 124, "Command timed out after 120 seconds."

    except Exception as error:
        return 1, str(error)

