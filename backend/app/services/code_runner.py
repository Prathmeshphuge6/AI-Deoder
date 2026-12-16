import os
import sys
import time
import tempfile
import subprocess
from app.schemas import CodeRunResponse

MAX_OUTPUT_LENGTH = 4000
TIMEOUT_SECONDS = 5.0
SANDBOX_DISCLAIMER = (
    "⚠️ LOCAL DEMO RUNNER: Executed in a temporary process with a 5.0s timeout and capped output. "
    "This local runner is intended ONLY for development and demonstration on localhost. "
    "It is NOT a secure multi-tenant sandbox. Production deployment requires Docker container isolation."
)


class CodeRunnerService:

    @staticmethod
    def run_code(code: str) -> CodeRunResponse:
        start_time = time.time()
        stdout_text = ""
        stderr_text = ""
        exit_code = 0

        # Replace carriage returns
        cleaned_code = code.replace("\r\n", "\n")

        # Create isolated temporary directory
        with tempfile.TemporaryDirectory(prefix="tutor_run_") as tmp_dir:
            script_path = os.path.join(tmp_dir, "script.py")
            with open(script_path, "w", encoding="utf-8") as f:
                f.write(cleaned_code)

            try:
                # Execute in separate subprocess using current Python interpreter
                proc = subprocess.run(
                    [sys.executable, "-u", "script.py"],
                    cwd=tmp_dir,
                    capture_output=True,
                    text=True,
                    timeout=TIMEOUT_SECONDS,
                    # Windows specific: prevent shell popups
                    shell=False
                )
                stdout_text = proc.stdout
                stderr_text = proc.stderr
                exit_code = proc.returncode

            except subprocess.TimeoutExpired as te:
                stdout_text = te.stdout if isinstance(te.stdout, str) else ""
                stderr_text = (
                    f"Execution timed out after {TIMEOUT_SECONDS}s!\n"
                    "Possible causes: infinite while/for loop or awaiting input().\n"
                    "Execution was automatically terminated."
                )
                exit_code = -1
            except Exception as ex:
                stderr_text = f"Execution system error: {str(ex)}"
                exit_code = -1

        elapsed_ms = round((time.time() - start_time) * 1000, 2)

        # Cap output if exceeds max length
        if len(stdout_text) > MAX_OUTPUT_LENGTH:
            stdout_text = (
                stdout_text[:MAX_OUTPUT_LENGTH]
                + f"\n\n[... Output truncated: exceeded {MAX_OUTPUT_LENGTH} characters limit ...]"
            )
        if len(stderr_text) > MAX_OUTPUT_LENGTH:
            stderr_text = (
                stderr_text[:MAX_OUTPUT_LENGTH]
                + f"\n\n[... Error output truncated: exceeded {MAX_OUTPUT_LENGTH} characters limit ...]"
            )

        return CodeRunResponse(
            stdout=stdout_text,
            stderr=stderr_text,
            exit_code=exit_code,
            execution_time_ms=elapsed_ms,
            warning=SANDBOX_DISCLAIMER
        )
