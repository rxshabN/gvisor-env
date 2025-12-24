import json
import os
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

INPUT_FILE = "hud_tasks.json"
OUTPUT_FILE = "src/hud_controller/extractors/gvisor_tasks1.py"

def generate_tasks():
    if not os.path.exists(INPUT_FILE):
        logger.error(f"Input file not found: {INPUT_FILE}")
        return

    try:
        with open(INPUT_FILE, "r") as f:
            tasks = json.load(f)
        logger.info(f"Loaded {len(tasks)} tasks from {INPUT_FILE}")
    except Exception as e:
        logger.error(f"Failed to load tasks: {e}")
        return

    output_code = """import logging
from hud_controller.spec import EnvironmentState, Grade, problem
from hud_controller.graders import AgentPatchGrader

logger = logging.getLogger(__name__)

# AUTOMATICALLY GENERATED FROM hud_tasks.json
"""

    for task in tasks:
        func_name = task['task_id'].replace("-", "_")
        safe_msg = task['message'].replace('"', "'").replace('\n', ' ')
        
        files_list = "\\n".join([f"  - {f}" for f in task.get('files', [])])
        
        description = f"""
Task: {task['task_id']}
Bug: {safe_msg}

Files to Modify:
{files_list}

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Modify the source files to fix the bug.
4. **VERIFY LOCALLY:** - You are explicitly ALLOWED and ENCOURAGED to run `bazel test //...` or `bazel test //pkg/path:target` in the terminal to verify your fix locally.
   - You can also attempt `go test ./pkg/...` if appropriate.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
"""

        task_code = f"""
@problem(
    id="{task['task_id']}",
    description=\"\"\"
{description}
    \"\"\",
    hints=[],
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="{task['buggy_commit']}",
    test="{task['golden_commit']}", 
    golden="{task['golden_commit']}",
)
def {func_name}(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="{task['buggy_commit']}",
            test="{task['golden_commit']}", 
            golden="{task['golden_commit']}",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files={json.dumps(task.get('files', []))}, 
        )
    ])
"""
        output_code += task_code

    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(output_code)

    logger.info(f"✅ Generated {len(tasks)} tasks in {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_tasks()