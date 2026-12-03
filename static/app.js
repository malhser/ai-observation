const goalInput = document.getElementById("goal");
const commandInput = document.getElementById("command");
const startBtn = document.getElementById("startBtn");
const executeBtn = document.getElementById("executeBtn");
const finishBtn = document.getElementById("finishBtn");
const taskStatus = document.getElementById("taskStatus");
const terminalOutput = document.getElementById("terminalOutput");
const guidance = document.getElementById("guidance");

let taskActive = false;

async function postJSON(url, data) {
    const response = await fetch(url, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    if (!response.ok) {
        throw new Error(result.error || "Request failed");
    }

    return result;
}

startBtn.addEventListener("click", async () => {
    const goal = goalInput.value.trim();

    if (!goal) {
        alert("Enter a task goal first.");
        return;
    }

    startBtn.disabled = true;
    taskStatus.textContent = "Starting task...";

    try {
        const result = await postJSON("/api/start", { goal });

        taskActive = true;
        taskStatus.textContent = "Active task: " + result.goal;
        terminalOutput.textContent = "Task started.";
        guidance.textContent = "Enter your first command.";
        executeBtn.disabled = false;
        finishBtn.disabled = false;
    } catch (error) {
        taskStatus.textContent = error.message;
    } finally {
        startBtn.disabled = false;
    }
});

executeBtn.addEventListener("click", async () => {
    const command = commandInput.value.trim();

    if (!command || !taskActive) {
        return;
    }

    executeBtn.disabled = true;
    guidance.textContent = "Executing command and analyzing result...";

    try {
        const result = await postJSON("/api/execute", { command });

        terminalOutput.textContent =
            "$ " + result.command +
            "\nExit code: " + result.exit_code +
            "\n\n" + (result.output || "(No output)");

        guidance.textContent = result.guidance;
        commandInput.value = "";
    } catch (error) {
        guidance.textContent = "Error: " + error.message;
    } finally {
        executeBtn.disabled = false;
    }
});

commandInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !executeBtn.disabled) {
        executeBtn.click();
    }
});

finishBtn.addEventListener("click", async () => {
    try {
        const result = await postJSON("/api/finish", {});

        taskActive = false;
        taskStatus.textContent = "Task session finished.";
        guidance.textContent = result.history || result.message;
        executeBtn.disabled = true;
        finishBtn.disabled = true;
    } catch (error) {
        guidance.textContent = "Error: " + error.message;
    }
});
