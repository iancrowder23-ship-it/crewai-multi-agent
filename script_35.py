import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tools.file_writer import FileWriterTool

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
tool = FileWriterTool(project_root=PROJECT_ROOT)

test_content = """
=== FILE: phase1/test/hello.js ===
console.log('Hello World');
module.exports = { test: true };
=== END FILE ===

=== FILE: phase1/test/config.json ===
{
    "name": "test",
    "version": "1.0.0"
}
=== END FILE ===
"""

result = tool._run(content=test_content, base_path="outputs")
print(result)