import subprocess
import shlex
import re
from typing import Literal
from langchain.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.agent_toolkits import FileManagementToolkit



search_tool = DuckDuckGoSearchRun()
file_management_toolkit = FileManagementToolkit(
    root_dir=('.agent_access'),
    selected_tools=["read_file", "write_file", "list_directory", "file_delete","copy_file","move_file"],
)
file_management_tools = file_management_toolkit.get_tools()



def is_harmful_command(command: str) -> tuple[bool, str]:
    """
    Analyzes a command for potentially harmful operations.
    Returns (is_harmful: bool, reason: str)
    """
                        
    # Normalize the command
    cmd_lower = command.lower().strip()
                                    
    # Critical system-level dangers
    critical_patterns = {
        r'\brm\s+-rf\s+/': "Attempting to recursively delete root directory",
        r'\brm\s+-rf\s+\*': "Attempting to recursively delete all files",
        r'\bdd\s+if=/dev/(zero|random)\s+of=/dev/[sh]d': "Attempting to wipe disk",
        r':\(\)\{\s*:\|:&\s*\};:': "Fork bomb detected",
        r'mkfs\.\w+': "Attempting to format filesystem",
        r'>\s*/dev/sd[a-z]': "Attempting to write directly to disk",
        r'\bchmod\s+-R\s+777\s+/': "Attempting to give all permissions to root",
    }
                                                                                                            
    for pattern, reason in critical_patterns.items():
        if re.search(pattern, cmd_lower):
            return True, f"CRITICAL: {reason}"
                                                                                                                                        
    # High-risk operations (may be legitimate, but require caution)
    high_risk_patterns = {
        r'\brm\s+-rf': "Recursive force deletion",
        r'\bsudo\s+rm': "Sudo deletion command",
        r'\bchmod\s+000': "Removing all permissions",
        r'\b(shutdown|reboot|halt|poweroff)\b': "System shutdown/reboot command",
        r'\biptables\s+-F': "Flushing firewall rules",
        r'\buseradd\b|\busermod\b|\buserdel\b': "User management command",
        r'\bkill\s+-9\s+1\b': "Attempting to kill init process",
        r'\b(wget|curl).*\|\s*(bash|sh)': "Piping remote script to shell",
        r'>\s*/etc/': "Writing to system configuration directory",
        r'\bmv\s+.*\s+/dev/null': "Moving files to /dev/null (deletion)",
        r'\bdd\b': "Direct disk write operation",
        r'\bnc\s+-.*-e': "Netcat with command execution (potential backdoor)",
    }
                                                                                                                                                                                                                                                        
    for pattern, reason in high_risk_patterns.items():
        if re.search(pattern, cmd_lower):
            return True, f"HIGH RISK: {reason}"
                                                                                                                                                                                                                                                                                    
    # Potentially dangerous file operations on system directories
    system_dirs = ['/etc', '/usr', '/bin', '/sbin', '/boot', '/sys', '/proc', '/dev']
    dangerous_ops = ['rm', 'rmdir', 'chmod', 'chown', 'mv']
                                                                                                                                                                                                                                                                                                    
    for op in dangerous_ops:
        for sys_dir in system_dirs:
            if re.search(rf'\b{op}\b.*{sys_dir}', cmd_lower):
                return True, f"DANGEROUS: {op} operation on system directory {sys_dir}"
                                                                                                                                                                                                                                                                                                                                                
    return False, "Command appears safe"


@tool
def execute_command(
    command: str,
    working_directory: str = "./data",
    timeout: int = 30,
    safety_check: bool = True
) -> dict:
    """
    Execute a shell command with safety checks.
                                                                                                                                                                                                                                                                                                                                                                                
    Args:
        command: The command to execute
        working_directory: Directory to execute the command in (default: ./data)
        timeout: Maximum execution time in seconds
        safety_check: Whether to perform safety checks (default: True)
                                                                                                                                                                                                                                                                                                                                                                                                                        
        Returns:
            dict with keys: success, stdout, stderr, return_code, error_message
    """
                                                                                                                                                                                                                                                                                                                                                                                                                                            
    # Safety check
    if safety_check:
        is_harmful, reason = is_harmful_command(command)
        if is_harmful:
            return {
                "success": False,
                "stdout": "",
                "stderr": "",
                "return_code": -1,
                "error_message": f"Command blocked: {reason}",
                "command": command
            }
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                
    try:
        # Execute the command
        result = subprocess.run(
            command,
            shell=True,
            cwd=working_directory,
            capture_output=True,
            text=True,
            timeout=timeout
        )
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            
        return {
            "success": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "return_code": result.returncode,
            "error_message": None if result.returncode == 0 else result.stderr,
            "command": command
        }
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "stdout": "",                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            
            "stderr": "",
            "return_code": -1,
            "error_message": f"Command timed out after {timeout} seconds",
            "command": command
        }
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                
    except Exception as e:
        return {
            "success": False,
            "stdout": "",
            "stderr": "",
            "return_code": -1,
            "error_message": f"Execution error: {str(e)}",
            "command": command
        }
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            