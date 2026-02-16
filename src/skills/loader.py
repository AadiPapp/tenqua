import os
import yaml

class Skill:
    def __init__(self, path):
        self.path = path
        self.metadata = self._load_metadata()
        self.name = self.metadata.get('name', os.path.basename(path))
        self.description = self.metadata.get('description', "No description provided.")

    def _load_metadata(self):
        md_path = os.path.join(self.path, 'SKILL.md')
        if not os.path.exists(md_path):
            return {}
        
        # Simple frontmatter parser since we don't want heavy dependencies
        with open(md_path, 'r') as f:
            content = f.read()
        
        if content.startswith('---'):
            try:
                parts = content.split('---', 2)
                if len(parts) >= 3:
                    return yaml.safe_load(parts[1])
            except Exception as e:
                print(f"Error parsing metadata for {self.path}: {e}")
        return {}
    
    def get_scripts(self):
        scripts_dir = os.path.join(self.path, 'scripts')
        if not os.path.exists(scripts_dir):
            return []
        return [f for f in os.listdir(scripts_dir) if f.endswith('.py') or f.endswith('.sh')]

class SkillLoader:
    def __init__(self, skills_dirs):
        self.skills_dirs = skills_dirs
        self.skills = {}
        self.refresh()

    def refresh(self):
        self.skills = {}
        for directory in self.skills_dirs:
            if not os.path.exists(directory):
                continue
            for item in os.listdir(directory):
                full_path = os.path.join(directory, item)
                if os.path.isdir(full_path) and os.path.exists(os.path.join(full_path, 'SKILL.md')):
                    skill = Skill(full_path)
                    self.skills[skill.name] = skill

    def list_skills(self):
        return list(self.skills.values())

    def find_skill(self, query):
        # Exact match
        if query in self.skills:
            return self.skills[query]
        
        # Partial match in name or description
        for skill in self.skills.values():
            if query.lower() in skill.name.lower() or query.lower() in skill.description.lower():
                return skill
        return None
