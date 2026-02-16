import os
import subprocess
import sys
from src.skills.loader import SkillLoader

class TenquaAgent:
    def __init__(self, root_dir):
        self.root_dir = root_dir
        # Built-in skills path
        builtin_path = os.path.join(root_dir, 'builtin_skills')
        self.loader = SkillLoader([builtin_path])

    def list_capabilities(self):
        skills = self.loader.list_skills()
        print(f"Tenqua Agent loaded with {len(skills)} skills:")
        for skill in skills:
            print(f" - {skill.name}: {skill.description}")

    def run(self, user_input, args=[]):
        print(f"Tenqua processing: '{user_input}'")
        
        # 1. Intent Matching (Simple keyword search for now)
        skill = self.loader.find_skill(user_input)
        
        if not skill:
            print(f"I don't know how to '{user_input}'. Try listing skills.")
            return

        print(f"Selected Skill: {skill.name}")
        
        # 2. Execution
        # For this v0.1, we assume the skill has a primary script in 'scripts/'.
        # We'll look for the first python script.
        scripts = skill.get_scripts()
        if not scripts:
            print(f"Skill {skill.name} has no executable scripts.")
            return

        # Heuristic: Pick the longest filename (usually the main one) or specific names
        # Better: SKILL.md should specify entry point. For now, just pick the first .py
        script_name = scripts[0] # Default
        for s in scripts:
            if 'cleanup' in s or 'transfer' in s or 'kernel' in s or 'nav' in s:
                script_name = s
                break
        
        script_path = os.path.join(skill.path, 'scripts', script_name)
        
        print(f"Executing: {script_name} with args: {args}")
        print("-" * 40)
        
        cmd = [sys.executable, script_path] + args
        try:
            # Pass through stdin/stdout
            subprocess.run(cmd, check=False)
        except Exception as e:
            print(f"Execution failed: {e}")
        print("-" * 40)
