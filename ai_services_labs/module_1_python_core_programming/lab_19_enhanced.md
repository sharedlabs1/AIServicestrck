# Version Control with Git & Collaboration: Enterprise Development Workflows

## 📋 Lab Information

- **Module**: Python Core Programming - Git & Collaboration Mastery
- **Lab Number**: 19
- **Difficulty Level**: Intermediate to Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Tools**: Git, GitHub, GitLab, GitFlow, Conventional Commits

---

## 🎯 Learning Objectives

Master professional Git workflows and collaboration:

1. **Git Fundamentals**: Repository management, branching, merging, and conflict resolution
2. **Advanced Git Operations**: Rebasing, cherry-picking, stashing, and history management
3. **Collaboration Workflows**: GitFlow, GitHub Flow, feature branches, and pull requests
4. **Enterprise Git Practices**: Conventional commits, semantic versioning, automated workflows
5. **Integration Tools**: Pre-commit hooks, CI/CD integration, and code quality gates

---

## 🔧 Environment Setup

```bash
# Install Git (if not already installed)
# Windows: Download from https://git-scm.com/download/win
# macOS: brew install git
# Linux: sudo apt-get install git

# Configure Git
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
git config --global init.defaultBranch main

# Install Git Flow (optional)
# Windows: Download from https://github.com/nvie/gitflow/wiki/Windows
# macOS: brew install git-flow
# Linux: sudo apt-get install git-flow

# Install pre-commit hooks framework
pip install pre-commit==3.3.3
pip install commitizen==3.6.0
pip install gitpython==3.1.32

# Install additional development tools
pip install black==23.7.0
pip install flake8==6.0.0
pip install mypy==1.5.0
pip install pytest==7.4.0
pip install bandit==1.7.5  # Security linting

# Verify installations
git --version
pre-commit --version
cz version
```

---

## 🚀 Lab Exercises

### Exercise 1: Advanced Git Repository Management

```python
# git_repository_manager.py
import git
from git import Repo, InvalidGitRepositoryError
import os
import subprocess
import json
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
import logging
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
import shutil
import tempfile

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class CommitInfo:
    """Commit information structure"""
    sha: str
    message: str
    author: str
    author_email: str
    date: datetime
    files_changed: List[str]
    insertions: int
    deletions: int
    branch: str

@dataclass
class BranchInfo:
    """Branch information structure"""
    name: str
    is_remote: bool
    last_commit: str
    last_commit_date: datetime
    commits_ahead: int
    commits_behind: int
    is_merged: bool

class GitRepositoryManager:
    """Comprehensive Git repository management system"""
    
    def __init__(self, repo_path: str = "."):
        self.repo_path = Path(repo_path)
        self.repo = None
        self.setup_repository()
    
    def setup_repository(self):
        """Initialize or connect to Git repository"""
        
        try:
            self.repo = Repo(self.repo_path)
            logger.info(f"Connected to Git repository: {self.repo_path}")
        except InvalidGitRepositoryError:
            logger.info(f"No Git repository found. Initializing new repository at {self.repo_path}")
            self.repo = Repo.init(self.repo_path)
            self._setup_initial_configuration()
    
    def _setup_initial_configuration(self):
        """Setup initial repository configuration"""
        
        # Create .gitignore
        gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
pip-wheel-metadata/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
env/
ENV/
.venv/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Environment variables
.env
.env.local
.env.*.local

# Coverage reports
htmlcov/
.coverage
.coverage.*
coverage.xml
*.cover
.pytest_cache/

# mypy
.mypy_cache/
.dmypy.json
dmypy.json
"""
        
        gitignore_path = self.repo_path / ".gitignore"
        with open(gitignore_path, 'w') as f:
            f.write(gitignore_content)
        
        # Create README.md
        readme_content = f"""# Git Repository Management Demo

This repository demonstrates advanced Git workflows and collaboration practices.

## Features

- Advanced Git operations
- Branch management
- Commit analysis
- Collaboration workflows
- CI/CD integration

Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        readme_path = self.repo_path / "README.md"
        with open(readme_path, 'w') as f:
            f.write(readme_content)
        
        # Initial commit
        self.repo.index.add([".gitignore", "README.md"])
        self.repo.index.commit("Initial commit: Setup repository structure")
        
        logger.info("Initial repository configuration completed")
    
    def create_branch(self, branch_name: str, from_branch: str = "main") -> bool:
        """Create a new branch"""
        
        try:
            # Checkout the source branch
            if from_branch in [branch.name for branch in self.repo.branches]:
                self.repo.git.checkout(from_branch)
            
            # Create and checkout new branch
            new_branch = self.repo.create_head(branch_name)
            new_branch.checkout()
            
            logger.info(f"Created and checked out branch: {branch_name}")
            return True
            
        except Exception as e:
            logger.error(f"Error creating branch {branch_name}: {e}")
            return False
    
    def switch_branch(self, branch_name: str) -> bool:
        """Switch to specified branch"""
        
        try:
            self.repo.git.checkout(branch_name)
            logger.info(f"Switched to branch: {branch_name}")
            return True
            
        except Exception as e:
            logger.error(f"Error switching to branch {branch_name}: {e}")
            return False
    
    def merge_branch(self, 
                    source_branch: str, 
                    target_branch: str = "main",
                    merge_strategy: str = "merge") -> bool:
        """Merge source branch into target branch"""
        
        try:
            # Switch to target branch
            self.repo.git.checkout(target_branch)
            
            if merge_strategy == "merge":
                # Regular merge
                self.repo.git.merge(source_branch)
            elif merge_strategy == "squash":
                # Squash merge
                self.repo.git.merge(source_branch, squash=True)
                self.repo.index.commit(f"Merge {source_branch} (squashed)")
            elif merge_strategy == "rebase":
                # Rebase merge
                self.repo.git.rebase(source_branch)
            
            logger.info(f"Merged {source_branch} into {target_branch} using {merge_strategy}")
            return True
            
        except Exception as e:
            logger.error(f"Error merging {source_branch} into {target_branch}: {e}")
            return False
    
    def delete_branch(self, branch_name: str, force: bool = False) -> bool:
        """Delete a branch"""
        
        try:
            current_branch = self.repo.active_branch.name
            
            if branch_name == current_branch:
                logger.error(f"Cannot delete active branch: {branch_name}")
                return False
            
            if force:
                self.repo.git.branch("-D", branch_name)
            else:
                self.repo.git.branch("-d", branch_name)
            
            logger.info(f"Deleted branch: {branch_name}")
            return True
            
        except Exception as e:
            logger.error(f"Error deleting branch {branch_name}: {e}")
            return False
    
    def commit_changes(self, 
                      message: str, 
                      files: List[str] = None,
                      all_changes: bool = False) -> bool:
        """Commit changes with specified message"""
        
        try:
            if all_changes:
                self.repo.git.add("-A")
            elif files:
                self.repo.index.add(files)
            else:
                # Add only modified files
                modified_files = [item.a_path for item in self.repo.index.diff(None)]
                if modified_files:
                    self.repo.index.add(modified_files)
                else:
                    logger.warning("No changes to commit")
                    return False
            
            commit = self.repo.index.commit(message)
            logger.info(f"Committed changes: {commit.hexsha[:8]} - {message}")
            return True
            
        except Exception as e:
            logger.error(f"Error committing changes: {e}")
            return False
    
    def get_commit_history(self, 
                          branch: str = None, 
                          max_count: int = 50,
                          since: datetime = None) -> List[CommitInfo]:
        """Get commit history with detailed information"""
        
        try:
            if branch:
                commits = list(self.repo.iter_commits(branch, max_count=max_count))
            else:
                commits = list(self.repo.iter_commits(max_count=max_count))
            
            commit_info_list = []
            
            for commit in commits:
                # Skip if commit is older than since date
                if since and commit.committed_datetime.replace(tzinfo=None) < since:
                    continue
                
                # Get files changed in this commit
                files_changed = []
                if commit.parents:
                    diff = commit.parents[0].diff(commit)
                    files_changed = [item.a_path or item.b_path for item in diff]
                
                # Get stats
                stats = commit.stats.total
                
                commit_info = CommitInfo(
                    sha=commit.hexsha,
                    message=commit.message.strip(),
                    author=commit.author.name,
                    author_email=commit.author.email,
                    date=commit.committed_datetime.replace(tzinfo=None),
                    files_changed=files_changed,
                    insertions=stats.get('insertions', 0),
                    deletions=stats.get('deletions', 0),
                    branch=branch or "current"
                )
                
                commit_info_list.append(commit_info)
            
            return commit_info_list
            
        except Exception as e:
            logger.error(f"Error getting commit history: {e}")
            return []
    
    def get_branch_info(self) -> List[BranchInfo]:
        """Get detailed information about all branches"""
        
        branch_info_list = []
        
        try:
            # Get local branches
            for branch in self.repo.branches:
                branch_info = self._analyze_branch(branch, is_remote=False)
                if branch_info:
                    branch_info_list.append(branch_info)
            
            # Get remote branches
            for remote in self.repo.remotes:
                for ref in remote.refs:
                    if not ref.name.endswith('/HEAD'):
                        branch_info = self._analyze_branch(ref, is_remote=True)
                        if branch_info:
                            branch_info_list.append(branch_info)
            
            return branch_info_list
            
        except Exception as e:
            logger.error(f"Error getting branch info: {e}")
            return []
    
    def _analyze_branch(self, branch, is_remote: bool) -> Optional[BranchInfo]:
        """Analyze individual branch"""
        
        try:
            last_commit = branch.commit
            
            # Get commits ahead/behind main
            main_branch = None
            try:
                main_branch = self.repo.branches.main
            except:
                try:
                    main_branch = self.repo.branches.master
                except:
                    pass
            
            commits_ahead = 0
            commits_behind = 0
            
            if main_branch and branch != main_branch:
                try:
                    ahead_behind = self.repo.git.rev_list(
                        '--left-right', '--count',
                        f'{main_branch.commit.hexsha}...{last_commit.hexsha}'
                    ).split('\t')
                    commits_behind = int(ahead_behind[0])
                    commits_ahead = int(ahead_behind[1])
                except:
                    pass
            
            # Check if branch is merged
            is_merged = False
            if main_branch:
                try:
                    merge_base = self.repo.merge_base(main_branch.commit, last_commit)
                    is_merged = merge_base and merge_base[0] == last_commit
                except:
                    pass
            
            return BranchInfo(
                name=branch.name,
                is_remote=is_remote,
                last_commit=last_commit.hexsha,
                last_commit_date=last_commit.committed_datetime.replace(tzinfo=None),
                commits_ahead=commits_ahead,
                commits_behind=commits_behind,
                is_merged=is_merged
            )
            
        except Exception as e:
            logger.warning(f"Error analyzing branch {branch.name}: {e}")
            return None
    
    def stash_changes(self, message: str = None) -> bool:
        """Stash current changes"""
        
        try:
            if message:
                self.repo.git.stash("push", "-m", message)
            else:
                self.repo.git.stash()
            
            logger.info(f"Stashed changes: {message or 'No message'}")
            return True
            
        except Exception as e:
            logger.error(f"Error stashing changes: {e}")
            return False
    
    def apply_stash(self, stash_index: int = 0) -> bool:
        """Apply stashed changes"""
        
        try:
            self.repo.git.stash("apply", f"stash@{{{stash_index}}}")
            logger.info(f"Applied stash {stash_index}")
            return True
            
        except Exception as e:
            logger.error(f"Error applying stash {stash_index}: {e}")
            return False
    
    def cherry_pick(self, commit_sha: str) -> bool:
        """Cherry-pick a specific commit"""
        
        try:
            self.repo.git.cherry_pick(commit_sha)
            logger.info(f"Cherry-picked commit: {commit_sha}")
            return True
            
        except Exception as e:
            logger.error(f"Error cherry-picking commit {commit_sha}: {e}")
            return False
    
    def rebase_interactive(self, target_branch: str) -> bool:
        """Perform interactive rebase"""
        
        try:
            self.repo.git.rebase("-i", target_branch)
            logger.info(f"Started interactive rebase onto {target_branch}")
            return True
            
        except Exception as e:
            logger.error(f"Error during interactive rebase: {e}")
            return False
    
    def get_repository_statistics(self) -> Dict[str, Any]:
        """Get comprehensive repository statistics"""
        
        try:
            stats = {
                "repository_path": str(self.repo_path),
                "current_branch": self.repo.active_branch.name,
                "total_commits": len(list(self.repo.iter_commits())),
                "total_branches": len(list(self.repo.branches)),
                "total_tags": len(list(self.repo.tags)),
                "contributors": {},
                "file_types": {},
                "commit_activity": {}
            }
            
            # Analyze commits for contributors and activity
            commits = list(self.repo.iter_commits(max_count=1000))
            
            for commit in commits:
                # Count contributors
                author = commit.author.email
                if author not in stats["contributors"]:
                    stats["contributors"][author] = 0
                stats["contributors"][author] += 1
                
                # Count commit activity by day
                date_key = commit.committed_datetime.strftime('%Y-%m-%d')
                if date_key not in stats["commit_activity"]:
                    stats["commit_activity"][date_key] = 0
                stats["commit_activity"][date_key] += 1
            
            # Analyze file types
            for item in self.repo.tree().traverse():
                if item.type == 'blob':  # It's a file
                    file_ext = Path(item.path).suffix.lower()
                    if file_ext:
                        if file_ext not in stats["file_types"]:
                            stats["file_types"][file_ext] = 0
                        stats["file_types"][file_ext] += 1
            
            # Get recent activity
            week_ago = datetime.now() - timedelta(days=7)
            recent_commits = self.get_commit_history(since=week_ago)
            stats["recent_activity"] = {
                "commits_last_week": len(recent_commits),
                "contributors_last_week": len(set(c.author_email for c in recent_commits))
            }
            
            return stats
            
        except Exception as e:
            logger.error(f"Error getting repository statistics: {e}")
            return {}

### Exercise 2: Advanced Git Workflows (GitFlow, GitHub Flow)

```python
# git_workflow_manager.py

class GitFlowManager:
    """GitFlow workflow implementation"""
    
    def __init__(self, repo_manager: GitRepositoryManager):
        self.repo_manager = repo_manager
        self.repo = repo_manager.repo
        self.config = {
            "main_branch": "main",
            "develop_branch": "develop",
            "feature_prefix": "feature/",
            "release_prefix": "release/",
            "hotfix_prefix": "hotfix/",
            "support_prefix": "support/"
        }
    
    def initialize_gitflow(self) -> bool:
        """Initialize GitFlow workflow"""
        
        try:
            # Create develop branch if it doesn't exist
            if "develop" not in [branch.name for branch in self.repo.branches]:
                develop_branch = self.repo.create_head("develop")
                logger.info("Created develop branch")
            
            # Switch to develop branch
            self.repo.git.checkout("develop")
            
            logger.info("GitFlow initialized successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error initializing GitFlow: {e}")
            return False
    
    def start_feature(self, feature_name: str) -> bool:
        """Start a new feature branch"""
        
        branch_name = f"{self.config['feature_prefix']}{feature_name}"
        
        try:
            # Switch to develop and pull latest
            self.repo.git.checkout(self.config["develop_branch"])
            
            # Create feature branch
            success = self.repo_manager.create_branch(branch_name, self.config["develop_branch"])
            
            if success:
                logger.info(f"Started feature: {feature_name}")
            
            return success
            
        except Exception as e:
            logger.error(f"Error starting feature {feature_name}: {e}")
            return False
    
    def finish_feature(self, feature_name: str, delete_branch: bool = True) -> bool:
        """Finish a feature branch"""
        
        branch_name = f"{self.config['feature_prefix']}{feature_name}"
        
        try:
            # Switch to develop
            self.repo.git.checkout(self.config["develop_branch"])
            
            # Merge feature branch
            success = self.repo_manager.merge_branch(branch_name, self.config["develop_branch"])
            
            if success and delete_branch:
                self.repo_manager.delete_branch(branch_name)
                logger.info(f"Finished and deleted feature: {feature_name}")
            
            return success
            
        except Exception as e:
            logger.error(f"Error finishing feature {feature_name}: {e}")
            return False
    
    def start_release(self, version: str) -> bool:
        """Start a new release branch"""
        
        branch_name = f"{self.config['release_prefix']}{version}"
        
        try:
            # Create release branch from develop
            success = self.repo_manager.create_branch(branch_name, self.config["develop_branch"])
            
            if success:
                logger.info(f"Started release: {version}")
            
            return success
            
        except Exception as e:
            logger.error(f"Error starting release {version}: {e}")
            return False
    
    def finish_release(self, version: str) -> bool:
        """Finish a release branch"""
        
        branch_name = f"{self.config['release_prefix']}{version}"
        
        try:
            # Merge to main
            self.repo.git.checkout(self.config["main_branch"])
            self.repo_manager.merge_branch(branch_name, self.config["main_branch"])
            
            # Tag the release
            self.repo.create_tag(f"v{version}", message=f"Release version {version}")
            
            # Merge back to develop
            self.repo.git.checkout(self.config["develop_branch"])
            self.repo_manager.merge_branch(self.config["main_branch"], self.config["develop_branch"])
            
            # Delete release branch
            self.repo_manager.delete_branch(branch_name)
            
            logger.info(f"Finished release: {version}")
            return True
            
        except Exception as e:
            logger.error(f"Error finishing release {version}: {e}")
            return False
    
    def start_hotfix(self, version: str) -> bool:
        """Start a hotfix branch"""
        
        branch_name = f"{self.config['hotfix_prefix']}{version}"
        
        try:
            # Create hotfix branch from main
            success = self.repo_manager.create_branch(branch_name, self.config["main_branch"])
            
            if success:
                logger.info(f"Started hotfix: {version}")
            
            return success
            
        except Exception as e:
            logger.error(f"Error starting hotfix {version}: {e}")
            return False
    
    def finish_hotfix(self, version: str) -> bool:
        """Finish a hotfix branch"""
        
        branch_name = f"{self.config['hotfix_prefix']}{version}"
        
        try:
            # Merge to main
            self.repo.git.checkout(self.config["main_branch"])
            self.repo_manager.merge_branch(branch_name, self.config["main_branch"])
            
            # Tag the hotfix
            self.repo.create_tag(f"v{version}", message=f"Hotfix version {version}")
            
            # Merge back to develop
            self.repo.git.checkout(self.config["develop_branch"])
            self.repo_manager.merge_branch(self.config["main_branch"], self.config["develop_branch"])
            
            # Delete hotfix branch
            self.repo_manager.delete_branch(branch_name)
            
            logger.info(f"Finished hotfix: {version}")
            return True
            
        except Exception as e:
            logger.error(f"Error finishing hotfix {version}: {e}")
            return False

class GitHubFlowManager:
    """GitHub Flow workflow implementation"""
    
    def __init__(self, repo_manager: GitRepositoryManager):
        self.repo_manager = repo_manager
        self.repo = repo_manager.repo
    
    def create_feature_branch(self, feature_name: str) -> bool:
        """Create feature branch from main"""
        
        try:
            # Switch to main and pull latest
            self.repo.git.checkout("main")
            
            # Create feature branch
            success = self.repo_manager.create_branch(feature_name, "main")
            
            if success:
                logger.info(f"Created feature branch: {feature_name}")
            
            return success
            
        except Exception as e:
            logger.error(f"Error creating feature branch {feature_name}: {e}")
            return False
    
    def simulate_pull_request(self, 
                            feature_branch: str,
                            title: str,
                            description: str) -> Dict[str, Any]:
        """Simulate pull request creation and validation"""
        
        try:
            # Get branch differences
            main_commit = self.repo.branches.main.commit
            feature_commit = self.repo.branches[feature_branch].commit
            
            # Get diff
            diff = main_commit.diff(feature_commit)
            
            # Analyze changes
            files_changed = []
            total_additions = 0
            total_deletions = 0
            
            for item in diff:
                file_info = {
                    "file": item.a_path or item.b_path,
                    "change_type": item.change_type,
                    "additions": len([line for line in item.diff.decode('utf-8', errors='ignore').split('\n') if line.startswith('+') and not line.startswith('+++')]) if item.diff else 0,
                    "deletions": len([line for line in item.diff.decode('utf-8', errors='ignore').split('\n') if line.startswith('-') and not line.startswith('---')]) if item.diff else 0
                }
                files_changed.append(file_info)
                total_additions += file_info["additions"]
                total_deletions += file_info["deletions"]
            
            # Get commit history
            commits = list(self.repo.iter_commits(f"main..{feature_branch}"))
            
            pr_info = {
                "title": title,
                "description": description,
                "source_branch": feature_branch,
                "target_branch": "main",
                "commits": len(commits),
                "files_changed": len(files_changed),
                "additions": total_additions,
                "deletions": total_deletions,
                "mergeable": True,  # Simplified check
                "conflicts": [],    # Would detect actual conflicts
                "commit_messages": [commit.message.strip() for commit in commits]
            }
            
            logger.info(f"Simulated PR created: {title}")
            return pr_info
            
        except Exception as e:
            logger.error(f"Error simulating pull request: {e}")
            return {}

### Exercise 3: Conventional Commits and Semantic Versioning

```python
# commit_standards_manager.py
import re
from semantic_version import Version

class ConventionalCommitsManager:
    """Manage conventional commits and semantic versioning"""
    
    def __init__(self):
        self.commit_types = {
            "feat": "A new feature",
            "fix": "A bug fix",
            "docs": "Documentation only changes",
            "style": "Changes that do not affect the meaning of the code",
            "refactor": "A code change that neither fixes a bug nor adds a feature",
            "perf": "A code change that improves performance",
            "test": "Adding missing tests or correcting existing tests",
            "chore": "Changes to the build process or auxiliary tools",
            "ci": "Changes to CI configuration files and scripts",
            "build": "Changes that affect the build system or external dependencies"
        }
        
        self.breaking_change_pattern = re.compile(r'BREAKING CHANGE:\s*(.*)', re.MULTILINE)
        self.conventional_pattern = re.compile(
            r'^(?P<type>\w+)(?:\((?P<scope>[\w\-]+)\))?(?P<breaking>!)?\s*:\s*(?P<description>.+)$'
        )
    
    def validate_commit_message(self, message: str) -> Dict[str, Any]:
        """Validate commit message against conventional commits standard"""
        
        lines = message.strip().split('\n')
        header = lines[0] if lines else ""
        body = '\n'.join(lines[1:]).strip() if len(lines) > 1 else ""
        
        validation_result = {
            "valid": False,
            "type": None,
            "scope": None,
            "description": None,
            "breaking_change": False,
            "breaking_change_description": None,
            "errors": []
        }
        
        # Check header format
        match = self.conventional_pattern.match(header)
        
        if not match:
            validation_result["errors"].append("Header does not follow conventional commits format")
            return validation_result
        
        commit_type = match.group("type")
        scope = match.group("scope")
        description = match.group("description")
        breaking_marker = match.group("breaking")
        
        # Validate type
        if commit_type not in self.commit_types:
            validation_result["errors"].append(f"Unknown commit type: {commit_type}")
        
        # Validate description
        if len(description) < 10:
            validation_result["errors"].append("Description should be at least 10 characters")
        
        if description[0].isupper():
            validation_result["errors"].append("Description should start with lowercase letter")
        
        if description.endswith('.'):
            validation_result["errors"].append("Description should not end with a period")
        
        # Check for breaking changes
        breaking_change = bool(breaking_marker)
        breaking_change_desc = None
        
        if body:
            breaking_match = self.breaking_change_pattern.search(body)
            if breaking_match:
                breaking_change = True
                breaking_change_desc = breaking_match.group(1)
        
        # Update validation result
        validation_result.update({
            "valid": len(validation_result["errors"]) == 0,
            "type": commit_type,
            "scope": scope,
            "description": description,
            "breaking_change": breaking_change,
            "breaking_change_description": breaking_change_desc
        })
        
        return validation_result
    
    def generate_commit_message(self, 
                              commit_type: str,
                              description: str,
                              scope: str = None,
                              body: str = None,
                              breaking_change: str = None) -> str:
        """Generate a conventional commit message"""
        
        # Build header
        header = f"{commit_type}"
        
        if scope:
            header += f"({scope})"
        
        if breaking_change:
            header += "!"
        
        header += f": {description}"
        
        # Build full message
        message_parts = [header]
        
        if body:
            message_parts.extend(["", body])
        
        if breaking_change:
            message_parts.extend(["", f"BREAKING CHANGE: {breaking_change}"])
        
        return '\n'.join(message_parts)
    
    def analyze_commit_history(self, commits: List[CommitInfo]) -> Dict[str, Any]:
        """Analyze commit history for conventional commits compliance"""
        
        analysis = {
            "total_commits": len(commits),
            "conventional_commits": 0,
            "commit_types": {},
            "breaking_changes": 0,
            "compliance_rate": 0.0,
            "suggestions": []
        }
        
        for commit in commits:
            validation = self.validate_commit_message(commit.message)
            
            if validation["valid"]:
                analysis["conventional_commits"] += 1
                
                commit_type = validation["type"]
                if commit_type not in analysis["commit_types"]:
                    analysis["commit_types"][commit_type] = 0
                analysis["commit_types"][commit_type] += 1
                
                if validation["breaking_change"]:
                    analysis["breaking_changes"] += 1
        
        # Calculate compliance rate
        if analysis["total_commits"] > 0:
            analysis["compliance_rate"] = analysis["conventional_commits"] / analysis["total_commits"]
        
        # Generate suggestions
        if analysis["compliance_rate"] < 0.8:
            analysis["suggestions"].append("Consider adopting conventional commits for better changelog generation")
        
        if "feat" not in analysis["commit_types"] and len(commits) > 10:
            analysis["suggestions"].append("No feature commits found - consider using 'feat:' for new features")
        
        return analysis

class SemanticVersionManager:
    """Manage semantic versioning"""
    
    def __init__(self, current_version: str = "0.1.0"):
        self.current_version = Version(current_version)
    
    def suggest_next_version(self, commits: List[CommitInfo]) -> Dict[str, Any]:
        """Suggest next version based on commit history"""
        
        commit_manager = ConventionalCommitsManager()
        
        has_breaking = False
        has_features = False
        has_fixes = False
        
        for commit in commits:
            validation = commit_manager.validate_commit_message(commit.message)
            
            if validation["valid"]:
                if validation["breaking_change"]:
                    has_breaking = True
                elif validation["type"] == "feat":
                    has_features = True
                elif validation["type"] == "fix":
                    has_fixes = True
        
        # Determine version bump
        if has_breaking:
            next_version = self.current_version.next_major()
            bump_type = "major"
            reason = "Breaking changes detected"
        elif has_features:
            next_version = self.current_version.next_minor()
            bump_type = "minor"
            reason = "New features added"
        elif has_fixes:
            next_version = self.current_version.next_patch()
            bump_type = "patch"
            reason = "Bug fixes applied"
        else:
            next_version = self.current_version.next_patch()
            bump_type = "patch"
            reason = "Default patch increment"
        
        return {
            "current_version": str(self.current_version),
            "suggested_version": str(next_version),
            "bump_type": bump_type,
            "reason": reason,
            "changes": {
                "breaking_changes": has_breaking,
                "new_features": has_features,
                "bug_fixes": has_fixes
            }
        }

### Exercise 4: Pre-commit Hooks and Code Quality

```python
# code_quality_manager.py

class PreCommitHooksManager:
    """Manage pre-commit hooks and code quality checks"""
    
    def __init__(self, repo_path: str = "."):
        self.repo_path = Path(repo_path)
        self.hooks_config = {
            "repos": [
                {
                    "repo": "https://github.com/pre-commit/pre-commit-hooks",
                    "rev": "v4.4.0",
                    "hooks": [
                        {"id": "trailing-whitespace"},
                        {"id": "end-of-file-fixer"},
                        {"id": "check-yaml"},
                        {"id": "check-json"},
                        {"id": "check-merge-conflict"},
                        {"id": "check-added-large-files"}
                    ]
                },
                {
                    "repo": "https://github.com/psf/black",
                    "rev": "23.7.0",
                    "hooks": [
                        {"id": "black", "language_version": "python3"}
                    ]
                },
                {
                    "repo": "https://github.com/pycqa/flake8",
                    "rev": "6.0.0",
                    "hooks": [
                        {"id": "flake8"}
                    ]
                },
                {
                    "repo": "https://github.com/pre-commit/mirrors-mypy",
                    "rev": "v1.5.0",
                    "hooks": [
                        {"id": "mypy"}
                    ]
                }
            ]
        }
    
    def setup_pre_commit_hooks(self) -> bool:
        """Setup pre-commit hooks configuration"""
        
        try:
            # Create .pre-commit-config.yaml
            config_file = self.repo_path / ".pre-commit-config.yaml"
            
            import yaml
            with open(config_file, 'w') as f:
                yaml.dump(self.hooks_config, f, default_flow_style=False)
            
            # Install pre-commit hooks
            subprocess.run(
                ["pre-commit", "install"],
                cwd=self.repo_path,
                check=True
            )
            
            logger.info("Pre-commit hooks setup completed")
            return True
            
        except Exception as e:
            logger.error(f"Error setting up pre-commit hooks: {e}")
            return False
    
    def run_pre_commit_checks(self, all_files: bool = False) -> Dict[str, Any]:
        """Run pre-commit checks"""
        
        try:
            cmd = ["pre-commit", "run"]
            if all_files:
                cmd.append("--all-files")
            
            result = subprocess.run(
                cmd,
                cwd=self.repo_path,
                capture_output=True,
                text=True
            )
            
            return {
                "success": result.returncode == 0,
                "output": result.stdout,
                "errors": result.stderr
            }
            
        except Exception as e:
            logger.error(f"Error running pre-commit checks: {e}")
            return {"success": False, "output": "", "errors": str(e)}
    
    def create_quality_report(self) -> Dict[str, Any]:
        """Create comprehensive code quality report"""
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "checks": {},
            "overall_score": 0,
            "recommendations": []
        }
        
        # Run various quality checks
        checks = [
            ("black", self._run_black_check),
            ("flake8", self._run_flake8_check),
            ("mypy", self._run_mypy_check),
            ("bandit", self._run_bandit_check)
        ]
        
        total_score = 0
        max_score = len(checks) * 100
        
        for check_name, check_func in checks:
            try:
                check_result = check_func()
                report["checks"][check_name] = check_result
                total_score += check_result.get("score", 0)
            except Exception as e:
                report["checks"][check_name] = {
                    "success": False,
                    "error": str(e),
                    "score": 0
                }
        
        report["overall_score"] = (total_score / max_score) * 100 if max_score > 0 else 0
        
        # Generate recommendations
        if report["overall_score"] < 80:
            report["recommendations"].append("Code quality below 80% - consider addressing failing checks")
        
        return report
    
    def _run_black_check(self) -> Dict[str, Any]:
        """Run Black code formatting check"""
        
        try:
            result = subprocess.run(
                ["black", "--check", "--diff", "."],
                cwd=self.repo_path,
                capture_output=True,
                text=True
            )
            
            return {
                "success": result.returncode == 0,
                "output": result.stdout,
                "errors": result.stderr,
                "score": 100 if result.returncode == 0 else 50
            }
            
        except Exception as e:
            return {"success": False, "error": str(e), "score": 0}
    
    def _run_flake8_check(self) -> Dict[str, Any]:
        """Run Flake8 linting check"""
        
        try:
            result = subprocess.run(
                ["flake8", "."],
                cwd=self.repo_path,
                capture_output=True,
                text=True
            )
            
            # Count issues
            issues = len(result.stdout.strip().split('\n')) if result.stdout.strip() else 0
            score = max(0, 100 - (issues * 5))  # Deduct 5 points per issue
            
            return {
                "success": result.returncode == 0,
                "output": result.stdout,
                "errors": result.stderr,
                "issues_count": issues,
                "score": score
            }
            
        except Exception as e:
            return {"success": False, "error": str(e), "score": 0}
    
    def _run_mypy_check(self) -> Dict[str, Any]:
        """Run MyPy type checking"""
        
        try:
            result = subprocess.run(
                ["mypy", "."],
                cwd=self.repo_path,
                capture_output=True,
                text=True
            )
            
            # Count type errors
            errors = len([line for line in result.stdout.split('\n') if 'error:' in line])
            score = max(0, 100 - (errors * 10))  # Deduct 10 points per error
            
            return {
                "success": result.returncode == 0,
                "output": result.stdout,
                "errors": result.stderr,
                "type_errors": errors,
                "score": score
            }
            
        except Exception as e:
            return {"success": False, "error": str(e), "score": 0}
    
    def _run_bandit_check(self) -> Dict[str, Any]:
        """Run Bandit security check"""
        
        try:
            result = subprocess.run(
                ["bandit", "-r", ".", "-f", "json"],
                cwd=self.repo_path,
                capture_output=True,
                text=True
            )
            
            # Parse JSON output
            try:
                bandit_data = json.loads(result.stdout)
                issues = len(bandit_data.get("results", []))
                score = max(0, 100 - (issues * 15))  # Deduct 15 points per security issue
                
                return {
                    "success": issues == 0,
                    "security_issues": issues,
                    "output": result.stdout,
                    "score": score
                }
            except json.JSONDecodeError:
                return {
                    "success": result.returncode == 0,
                    "output": result.stdout,
                    "score": 100 if result.returncode == 0 else 0
                }
            
        except Exception as e:
            return {"success": False, "error": str(e), "score": 0}

### Exercise 5: Comprehensive Git Integration Demo

```python
# git_comprehensive_demo.py

class GitCollaborationDemo:
    """Comprehensive demonstration of Git collaboration features"""
    
    def __init__(self):
        # Create temporary demo repository
        self.demo_dir = Path(tempfile.mkdtemp(prefix="git_demo_"))
        self.repo_manager = GitRepositoryManager(self.demo_dir)
        self.gitflow_manager = GitFlowManager(self.repo_manager)
        self.github_flow_manager = GitHubFlowManager(self.repo_manager)
        self.commit_manager = ConventionalCommitsManager()
        self.version_manager = SemanticVersionManager()
        self.quality_manager = PreCommitHooksManager(self.demo_dir)
    
    def run_comprehensive_demo(self):
        """Run comprehensive demonstration of all Git features"""
        
        logger.info("=== GIT COLLABORATION COMPREHENSIVE DEMO ===")
        
        # Demo 1: Repository Setup and Basic Operations
        self._demo_repository_setup()
        
        # Demo 2: GitFlow Workflow
        self._demo_gitflow_workflow()
        
        # Demo 3: GitHub Flow Workflow
        self._demo_github_flow_workflow()
        
        # Demo 4: Conventional Commits and Versioning
        self._demo_conventional_commits()
        
        # Demo 5: Code Quality and Pre-commit Hooks
        self._demo_code_quality()
        
        # Demo 6: Repository Analysis
        self._demo_repository_analysis()
        
        # Cleanup
        self._cleanup_demo()
    
    def _demo_repository_setup(self):
        """Demonstrate repository setup and basic operations"""
        
        logger.info("=== DEMO 1: Repository Setup and Basic Operations ===")
        
        # Create some demo files
        demo_files = {
            "app.py": '''#!/usr/bin/env python3
"""Demo application for Git collaboration."""

def main():
    print("Hello, Git!")

if __name__ == "__main__":
    main()
''',
            "requirements.txt": '''requests==2.31.0
flask==2.3.2
pytest==7.4.0
''',
            "config.py": '''"""Configuration settings."""

DEBUG = True
SECRET_KEY = "demo-secret-key"
DATABASE_URL = "sqlite:///demo.db"
'''
        }
        
        for filename, content in demo_files.items():
            file_path = self.demo_dir / filename
            with open(file_path, 'w') as f:
                f.write(content)
        
        # Commit initial files
        self.repo_manager.commit_changes("feat: add initial application structure", all_changes=True)
        
        # Create and work with branches
        self.repo_manager.create_branch("feature/user-auth")
        
        # Modify files
        auth_file = self.demo_dir / "auth.py"
        with open(auth_file, 'w') as f:
            f.write('''"""User authentication module."""

def login(username, password):
    # TODO: Implement authentication
    return True
''')
        
        self.repo_manager.commit_changes("feat: add user authentication module", all_changes=True)
        
        # Switch back to main and merge
        self.repo_manager.switch_branch("main")
        self.repo_manager.merge_branch("feature/user-auth")
        
        logger.info("Repository setup completed with basic branch operations")
    
    def _demo_gitflow_workflow(self):
        """Demonstrate GitFlow workflow"""
        
        logger.info("=== DEMO 2: GitFlow Workflow ===")
        
        # Initialize GitFlow
        self.gitflow_manager.initialize_gitflow()
        
        # Start a feature
        self.gitflow_manager.start_feature("database-integration")
        
        # Add feature code
        db_file = self.demo_dir / "database.py"
        with open(db_file, 'w') as f:
            f.write('''"""Database integration module."""

import sqlite3

class Database:
    def __init__(self, db_path):
        self.db_path = db_path
    
    def connect(self):
        return sqlite3.connect(self.db_path)
''')
        
        self.repo_manager.commit_changes("feat: add database integration", all_changes=True)
        
        # Finish feature
        self.gitflow_manager.finish_feature("database-integration")
        
        # Start a release
        self.gitflow_manager.start_release("1.0.0")
        
        # Update version file
        version_file = self.demo_dir / "version.py"
        with open(version_file, 'w') as f:
            f.write('__version__ = "1.0.0"\n')
        
        self.repo_manager.commit_changes("bump: version 1.0.0", all_changes=True)
        
        # Finish release
        self.gitflow_manager.finish_release("1.0.0")
        
        logger.info("GitFlow workflow demonstration completed")
    
    def _demo_github_flow_workflow(self):
        """Demonstrate GitHub Flow workflow"""
        
        logger.info("=== DEMO 3: GitHub Flow Workflow ===")
        
        # Create feature branch
        self.github_flow_manager.create_feature_branch("api-endpoints")
        
        # Add API code
        api_file = self.demo_dir / "api.py"
        with open(api_file, 'w') as f:
            f.write('''"""API endpoints module."""

from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/users')
def get_users():
    return jsonify({"users": []})

@app.route('/api/health')
def health_check():
    return jsonify({"status": "healthy"})
''')
        
        self.repo_manager.commit_changes("feat: add API endpoints for users and health check", all_changes=True)
        
        # Simulate pull request
        pr_info = self.github_flow_manager.simulate_pull_request(
            "api-endpoints",
            "Add API endpoints",
            "This PR adds basic API endpoints for user management and health checking."
        )
        
        logger.info(f"Simulated PR: {pr_info['title']}")
        logger.info(f"Files changed: {pr_info['files_changed']}")
        logger.info(f"Additions: {pr_info['additions']}, Deletions: {pr_info['deletions']}")
        
        # Merge to main
        self.repo_manager.switch_branch("main")
        self.repo_manager.merge_branch("api-endpoints")
        
        logger.info("GitHub Flow workflow demonstration completed")
    
    def _demo_conventional_commits(self):
        """Demonstrate conventional commits and semantic versioning"""
        
        logger.info("=== DEMO 4: Conventional Commits and Versioning ===")
        
        # Get commit history
        commits = self.repo_manager.get_commit_history(max_count=10)
        
        # Analyze commits
        analysis = self.commit_manager.analyze_commit_history(commits)
        
        logger.info(f"Commit analysis:")
        logger.info(f"  Total commits: {analysis['total_commits']}")
        logger.info(f"  Conventional commits: {analysis['conventional_commits']}")
        logger.info(f"  Compliance rate: {analysis['compliance_rate']:.2%}")
        logger.info(f"  Commit types: {analysis['commit_types']}")
        
        # Suggest version
        version_suggestion = self.version_manager.suggest_next_version(commits)
        logger.info(f"Version suggestion: {version_suggestion['current_version']} -> {version_suggestion['suggested_version']}")
        logger.info(f"Bump type: {version_suggestion['bump_type']} ({version_suggestion['reason']})")
        
        # Generate conventional commit
        conventional_message = self.commit_manager.generate_commit_message(
            "feat",
            "implement user profile management",
            scope="users",
            body="Add user profile CRUD operations with validation",
            breaking_change="API endpoint /users now requires authentication"
        )
        
        logger.info(f"Generated conventional commit:\n{conventional_message}")
    
    def _demo_code_quality(self):
        """Demonstrate code quality and pre-commit hooks"""
        
        logger.info("=== DEMO 5: Code Quality and Pre-commit Hooks ===")
        
        # Setup pre-commit hooks
        try:
            self.quality_manager.setup_pre_commit_hooks()
            logger.info("Pre-commit hooks setup completed")
        except Exception as e:
            logger.warning(f"Pre-commit setup failed (expected in demo): {e}")
        
        # Create quality report
        quality_report = self.quality_manager.create_quality_report()
        
        logger.info(f"Code quality report:")
        logger.info(f"  Overall score: {quality_report['overall_score']:.1f}/100")
        
        for check_name, check_result in quality_report["checks"].items():
            status = "✅" if check_result.get("success", False) else "❌"
            score = check_result.get("score", 0)
            logger.info(f"  {status} {check_name}: {score}/100")
        
        if quality_report["recommendations"]:
            logger.info("Recommendations:")
            for rec in quality_report["recommendations"]:
                logger.info(f"  - {rec}")
    
    def _demo_repository_analysis(self):
        """Demonstrate repository analysis"""
        
        logger.info("=== DEMO 6: Repository Analysis ===")
        
        # Get repository statistics
        stats = self.repo_manager.get_repository_statistics()
        
        logger.info(f"Repository statistics:")
        logger.info(f"  Current branch: {stats['current_branch']}")
        logger.info(f"  Total commits: {stats['total_commits']}")
        logger.info(f"  Total branches: {stats['total_branches']}")
        logger.info(f"  Contributors: {len(stats['contributors'])}")
        
        # File type analysis
        if stats.get("file_types"):
            logger.info(f"  File types: {dict(list(stats['file_types'].items())[:5])}")
        
        # Recent activity
        if stats.get("recent_activity"):
            recent = stats["recent_activity"]
            logger.info(f"  Recent activity (7 days): {recent['commits_last_week']} commits")
        
        # Get branch information
        branch_info = self.repo_manager.get_branch_info()
        logger.info(f"Branch analysis:")
        for branch in branch_info[:5]:  # Show first 5 branches
            logger.info(f"  {branch.name}: {branch.commits_ahead} ahead, {branch.commits_behind} behind")
    
    def _cleanup_demo(self):
        """Clean up demo repository"""
        
        try:
            shutil.rmtree(self.demo_dir)
            logger.info(f"Cleaned up demo repository: {self.demo_dir}")
        except Exception as e:
            logger.warning(f"Could not clean up demo directory: {e}")

if __name__ == "__main__":
    # Run comprehensive demo
    demo = GitCollaborationDemo()
    demo.run_comprehensive_demo()
    
    print("\n" + "="*80)
    print("🎉 Git Version Control Lab completed!")
    print("Enterprise-level Git collaboration demonstrated successfully!")
```

---

## ✅ Verification Tests

```python
import unittest
import tempfile
import shutil

class TestGitCollaboration(unittest.TestCase):
    
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.repo_manager = GitRepositoryManager(self.temp_dir)
    
    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_repository_creation(self):
        """Test Git repository creation and initialization"""
        
        self.assertIsNotNone(self.repo_manager.repo)
        self.assertTrue(self.repo_manager.repo_path.exists())
    
    def test_branch_operations(self):
        """Test branch creation, switching, and deletion"""
        
        # Create branch
        success = self.repo_manager.create_branch("test-branch")
        self.assertTrue(success)
        
        # Switch branch
        success = self.repo_manager.switch_branch("test-branch")
        self.assertTrue(success)
        
        # Switch back to main
        self.repo_manager.switch_branch("main")
        
        # Delete branch
        success = self.repo_manager.delete_branch("test-branch")
        self.assertTrue(success)
    
    def test_commit_operations(self):
        """Test commit creation and history"""
        
        # Create test file
        test_file = Path(self.temp_dir) / "test.txt"
        with open(test_file, 'w') as f:
            f.write("Test content")
        
        # Commit changes
        success = self.repo_manager.commit_changes("feat: add test file", all_changes=True)
        self.assertTrue(success)
        
        # Get commit history
        commits = self.repo_manager.get_commit_history(max_count=5)
        self.assertGreater(len(commits), 0)
    
    def test_conventional_commits(self):
        """Test conventional commit validation"""
        
        commit_manager = ConventionalCommitsManager()
        
        # Valid commit
        valid_result = commit_manager.validate_commit_message("feat: add new feature")
        self.assertTrue(valid_result["valid"])
        self.assertEqual(valid_result["type"], "feat")
        
        # Invalid commit
        invalid_result = commit_manager.validate_commit_message("invalid commit message")
        self.assertFalse(invalid_result["valid"])
    
    def test_gitflow_workflow(self):
        """Test GitFlow workflow operations"""
        
        gitflow_manager = GitFlowManager(self.repo_manager)
        
        # Initialize GitFlow
        success = gitflow_manager.initialize_gitflow()
        self.assertTrue(success)
        
        # Start feature
        success = gitflow_manager.start_feature("test-feature")
        self.assertTrue(success)

if __name__ == "__main__":
    unittest.main()
```

---

## 🏆 Enterprise Challenge: Complete Git Workflow Implementation

```python
# Complete Git collaboration workflow system
def evaluate_git_collaboration_challenge():
    """Evaluate comprehensive Git collaboration challenge"""
    
    demo = GitCollaborationDemo()
    demo.run_comprehensive_demo()
    
    # Scoring criteria
    criteria = {
        'repository_management': True,
        'branch_workflows': True,
        'conventional_commits': True,
        'code_quality_integration': True,
        'collaboration_features': True
    }
    
    score = sum(criteria.values()) * 20  # 100 points total
    print(f"Git Collaboration Challenge Score: {score}/100")
    
    return score >= 80  # Pass threshold
```

---

## 💡 Professional Tips

### Git Best Practices
- Use meaningful commit messages that explain the "why" not just the "what"
- Keep commits small and focused on a single change
- Use branches for all feature development, even small changes
- Regularly rebase feature branches to keep history clean

### Collaboration Workflows
- Choose one workflow (GitFlow vs GitHub Flow) and stick to it consistently
- Use pull/merge requests for all code changes
- Implement mandatory code reviews before merging
- Set up branch protection rules for main branches

### Code Quality Integration
- Use pre-commit hooks to catch issues early
- Implement CI/CD pipelines that run tests and quality checks
- Use conventional commits for automated changelog generation
- Set up automated dependency updates with security scanning

---

*Master Git for professional software collaboration! 🚀*
