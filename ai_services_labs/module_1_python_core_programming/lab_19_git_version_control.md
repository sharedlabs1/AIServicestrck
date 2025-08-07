# Git Version Control: Professional Collaboration Workflows

## 📋 Lab Information

- **Module**: Python Core Programming - Git Version Control Mastery
- **Lab Number**: 19
- **Difficulty Level**: Intermediate to Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Prerequisites**: Basic command line knowledge
- **Focus**: Pure Git commands and version control workflows

---

## 🎯 Learning Objectives

Master professional Git version control and collaboration:

1. **Git Fundamentals**: Repository creation, staging, committing, and history
2. **Branching Strategies**: Feature branches, Git Flow, GitHub Flow
3. **Collaboration Workflows**: Pull requests, code reviews, conflict resolution
4. **Advanced Git Operations**: Rebasing, cherry-picking, stashing, tagging
5. **Enterprise Practices**: Hooks, CI/CD integration, release management

---

## 🔧 Environment Setup

### Git Installation and Configuration

```bash
# Verify Git installation
git --version

# Global Git configuration
git config --global user.name "Your Full Name"
git config --global user.email "your.email@company.com"

# Set default branch name
git config --global init.defaultBranch main

# Configure editor (choose one)
git config --global core.editor "code --wait"     # VS Code
git config --global core.editor "vim"             # Vim
git config --global core.editor "nano"            # Nano

# Configure line ending handling
git config --global core.autocrlf true            # Windows
git config --global core.autocrlf input           # macOS/Linux

# Set up useful aliases
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.unstage "reset HEAD --"
git config --global alias.last "log -1 HEAD"
git config --global alias.visual "!gitk"
git config --global alias.lg "log --oneline --graph --decorate --all"
git config --global alias.undo "reset --soft HEAD~1"

# Configure merge tool (optional)
git config --global merge.tool vimdiff

# View all configurations
git config --list
```

### Create Practice Environment

```bash
# Create main project directory
mkdir git-masterclass
cd git-masterclass

# Create subdirectories for exercises
mkdir exercise-01-basics
mkdir exercise-02-branching
mkdir exercise-03-collaboration
mkdir exercise-04-advanced
mkdir exercise-05-enterprise

# Create sample project structure
mkdir sample-project
cd sample-project

# Initialize sample files
echo "# Sample Project" > README.md
echo "node_modules/" > .gitignore
echo "*.log" >> .gitignore
echo ".env" >> .gitignore

mkdir src docs tests
echo "console.log('Hello World');" > src/main.js
echo "# Documentation" > docs/README.md
echo "// Test file" > tests/main.test.js
```

---

## 🚀 Lab Exercises

### Exercise 1: Git Fundamentals and Repository Management

#### 1.1 Repository Initialization and Basic Operations

```bash
# Navigate to exercise directory
cd ../exercise-01-basics

# Initialize a new Git repository
git init

# Check repository status
git status

# Create initial project structure
mkdir src docs
echo "# My First Git Project" > README.md
echo "Hello, Git!" > src/hello.txt
echo "# Project Documentation" > docs/guide.md

# Create .gitignore file
cat << EOF > .gitignore
# Logs
*.log
logs/

# Dependencies
node_modules/
vendor/

# Environment files
.env
.env.local

# Build output
dist/
build/

# IDE files
.vscode/
.idea/
*.swp
*.swo

# OS files
.DS_Store
Thumbs.db
EOF

# Check status after creating files
git status

# Stage specific files
git add README.md
git status

# Stage all files
git add .
git status

# Make first commit
git commit -m "Initial commit: Add project structure and documentation"

# View commit history
git log
git log --oneline
git log --graph --oneline --all
```

#### 1.2 Working with Changes and History

```bash
# Modify existing files
echo "This project demonstrates Git fundamentals." >> README.md
echo "print('Hello from Python!')" > src/hello.py
echo "function greet() { console.log('Hello!'); }" > src/hello.js

# Check what changed
git status
git diff
git diff README.md

# Stage changes selectively
git add README.md
git add src/hello.py

# Check staged vs unstaged changes
git diff --staged
git diff

# Commit staged changes
git commit -m "Add project description and Python script"

# Add remaining changes
git add src/hello.js
git commit -m "Add JavaScript greeting function"

# View detailed history
git log --stat
git log --patch
git log --oneline --graph

# Show specific commit details
git show HEAD
git show HEAD~1
git show HEAD~2
```

#### 1.3 Undoing Changes

```bash
# Modify a file
echo "// This is a mistake" >> src/hello.js

# Unstage changes (if staged)
git add src/hello.js
git reset HEAD src/hello.js

# Discard working directory changes
git checkout -- src/hello.js

# OR using newer syntax
git restore src/hello.js

# Amend the last commit
echo "Author: Git Master" >> README.md
git add README.md
git commit --amend -m "Add project description, Python script, and author info"

# Soft reset (keep changes in working directory)
git reset --soft HEAD~1

# Mixed reset (default - keep changes in working directory, unstage)
git reset HEAD~1

# Hard reset (discard all changes - DANGEROUS!)
# git reset --hard HEAD~1

# Recover from reset using reflog
git reflog
# git reset --hard HEAD@{1}  # Uncomment to recover
```

### Exercise 2: Advanced Branching and Merging

#### 2.1 Branch Management

```bash
# Navigate to branching exercise
cd ../exercise-02-branching
git init
echo "# Branching Exercise" > README.md
git add README.md
git commit -m "Initial commit for branching exercise"

# Create and switch to new branch
git branch feature-login
git checkout feature-login

# OR create and switch in one command
git checkout -b feature-dashboard

# List all branches
git branch
git branch -a  # Include remote branches
git branch -v  # Show last commit on each branch

# Switch back to main
git checkout main

# Create multiple feature branches
git checkout -b feature-user-profile
echo "class UserProfile:" > user_profile.py
echo "    def __init__(self, name):" >> user_profile.py
echo "        self.name = name" >> user_profile.py
git add user_profile.py
git commit -m "Add user profile class"

# Switch to another branch
git checkout -b feature-authentication
echo "def authenticate(username, password):" > auth.py
echo "    # Authentication logic here" >> auth.py
echo "    return True" >> auth.py
git add auth.py
git commit -m "Add authentication function"

# Create hotfix branch
git checkout main
git checkout -b hotfix-security-patch
echo "# Security patch applied" >> README.md
git add README.md
git commit -m "Apply critical security patch"
```

#### 2.2 Merging Strategies

```bash
# Fast-forward merge
git checkout main
git merge hotfix-security-patch

# Delete merged branch
git branch -d hotfix-security-patch

# Three-way merge
git merge feature-user-profile

# View merge history
git log --graph --oneline

# Merge with no fast-forward (preserve branch history)
git merge --no-ff feature-authentication

# Delete merged branches
git branch -d feature-user-profile
git branch -d feature-authentication

# Handle merge conflicts
git checkout -b feature-config
echo "DATABASE_URL=localhost" > config.txt
git add config.txt
git commit -m "Add database config"

git checkout main
echo "DATABASE_URL=production.db" > config.txt
git add config.txt
git commit -m "Add production database config"

# This will create a conflict
git merge feature-config

# View conflict
cat config.txt

# Manually resolve conflict
cat << EOF > config.txt
DATABASE_URL=localhost
# Production: DATABASE_URL=production.db
EOF

git add config.txt
git commit -m "Resolve database config conflict"

# Clean up
git branch -d feature-config
```

#### 2.3 Rebasing and Cherry-picking

```bash
# Create branches for rebasing demo
git checkout -b feature-api
echo "def get_users():" > api.py
echo "    return []" >> api.py
git add api.py
git commit -m "Add get_users API"

echo "def create_user(data):" >> api.py
echo "    pass" >> api.py
git add api.py
git commit -m "Add create_user API"

# Make changes on main
git checkout main
echo "# API Documentation" > api_docs.md
git add api_docs.md
git commit -m "Add API documentation"

# Rebase feature branch onto main
git checkout feature-api
git rebase main

# Interactive rebase to clean up history
git rebase -i HEAD~2

# Cherry-pick specific commits
git checkout main
git log --oneline feature-api
# git cherry-pick <commit-hash>  # Pick specific commit

# Squash commits during merge
git merge --squash feature-api
git commit -m "Add user management API"

# Clean up
git branch -D feature-api
```

### Exercise 3: Collaboration and Remote Repositories

#### 3.1 Working with Remotes

```bash
# Navigate to collaboration exercise
cd ../exercise-03-collaboration

# Clone a repository (simulate remote work)
git clone ../exercise-02-branching collaborator-clone
cd collaborator-clone

# Add remote repository
git remote add upstream https://github.com/original/repo.git

# List remotes
git remote -v

# Fetch changes from remote
git fetch origin
git fetch upstream

# Pull changes (fetch + merge)
git pull origin main

# Push changes
git push origin main
git push origin feature-branch

# Set upstream tracking
git push -u origin feature-branch

# Force push (dangerous - use carefully)
# git push --force origin feature-branch
git push --force-with-lease origin feature-branch  # Safer option
```

#### 3.2 Collaboration Workflows

```bash
# GitHub Flow simulation
git checkout -b feature-user-management
echo "class User:" > user.py
echo "    def __init__(self, username):" >> user.py
echo "        self.username = username" >> user.py
git add user.py
git commit -m "Add User class"

echo "    def get_profile(self):" >> user.py
echo "        return self.username" >> user.py
git add user.py
git commit -m "Add get_profile method to User"

# Push feature branch
git push origin feature-user-management

# Simulate code review process
echo "    # TODO: Add validation" >> user.py
git add user.py
git commit -m "Add TODO for user validation"

# Address review feedback
echo "    def validate(self):" >> user.py
echo "        return len(self.username) > 0" >> user.py
git add user.py
git commit -m "Add user validation method"

# Update branch with latest main
git checkout main
git pull origin main
git checkout feature-user-management
git rebase main  # OR git merge main

# Final push
git push origin feature-user-management

# Simulate merge to main
git checkout main
git merge --no-ff feature-user-management
git push origin main

# Clean up
git branch -d feature-user-management
git push origin --delete feature-user-management
```

#### 3.3 Conflict Resolution

```bash
# Create conflicting changes
git checkout -b feature-conflict-demo
echo "def process_data(data):" > processor.py
echo "    return data.upper()" >> processor.py
git add processor.py
git commit -m "Add data processor - uppercase"

# Simulate another developer's changes
git checkout main
echo "def process_data(data):" > processor.py
echo "    return data.lower()" >> processor.py
git add processor.py
git commit -m "Add data processor - lowercase"

# Create merge conflict
git merge feature-conflict-demo

# View conflict markers
cat processor.py

# Resolve conflict manually
cat << EOF > processor.py
def process_data(data):
    # Process data with both transformations
    return data.strip().title()
EOF

git add processor.py
git commit -m "Resolve conflict: Use title case for data processing"

# Alternative: Use merge tools
# git mergetool

# Clean up
git branch -d feature-conflict-demo
```

### Exercise 4: Advanced Git Operations

#### 4.1 Stashing and Temporary Storage

```bash
# Navigate to advanced exercise
cd ../exercise-04-advanced
git init
echo "# Advanced Git Operations" > README.md
git add README.md
git commit -m "Initial commit for advanced operations"

# Start working on something
echo "def complex_function():" > work_in_progress.py
echo "    # This is incomplete" >> work_in_progress.py

# Need to switch branches quickly
git stash
git stash list

# Switch to different work
git checkout -b hotfix-urgent
echo "# Urgent fix applied" >> README.md
git add README.md
git commit -m "Apply urgent hotfix"

# Go back and continue work
git checkout main
git stash pop

# Continue working
echo "    return 'completed'" >> work_in_progress.py
git add work_in_progress.py
git commit -m "Complete complex function"

# Stash with message
echo "def another_function():" > temp_work.py
git stash push -m "Working on another function"

# Stash specific files
echo "temporary change" >> README.md
git stash push README.md -m "Temporary README change"

# List and apply specific stash
git stash list
git stash apply stash@{0}
git stash drop stash@{0}

# Clean up all stashes
git stash clear
```

#### 4.2 Tagging and Releases

```bash
# Create lightweight tag
git tag v1.0.0

# Create annotated tag (recommended)
git tag -a v1.0.1 -m "Release version 1.0.1 - Bug fixes"

# Tag specific commit
git log --oneline
git tag -a v0.9.0 <commit-hash> -m "Beta release"

# List tags
git tag
git tag -l "v1.*"

# Show tag information
git show v1.0.1

# Push tags to remote
git push origin v1.0.1
git push origin --tags

# Delete tags
git tag -d v0.9.0
git push origin --delete v0.9.0

# Checkout specific tag
git checkout v1.0.1
git checkout -b hotfix-v1.0.1 v1.0.1

# Return to main
git checkout main
```

#### 4.3 Git Hooks and Automation

```bash
# Navigate to hooks directory
cd .git/hooks

# Create pre-commit hook
cat << 'EOF' > pre-commit
#!/bin/sh
# Pre-commit hook to check for debugging statements

if git diff --cached | grep -E "(console\.log|debugger|print\()" >/dev/null; then
    echo "Error: Debugging statements found in staged files"
    echo "Please remove debugging statements before committing"
    exit 1
fi

echo "Pre-commit check passed"
exit 0
EOF

# Make hook executable
chmod +x pre-commit

# Test the hook
cd ..
echo "console.log('debug');" > debug_test.js
git add debug_test.js
# git commit -m "Test commit"  # This should fail

# Remove debug statement
echo "// Clean code" > debug_test.js
git add debug_test.js
git commit -m "Add clean JavaScript file"

# Create commit-msg hook
cat << 'EOF' > .git/hooks/commit-msg
#!/bin/sh
# Commit message hook to enforce format

commit_regex='^(feat|fix|docs|style|refactor|test|chore)(\(.+\))?: .{1,50}'

if ! grep -qE "$commit_regex" "$1"; then
    echo "Invalid commit message format"
    echo "Format: type(scope): description"
    echo "Types: feat, fix, docs, style, refactor, test, chore"
    echo "Example: feat(auth): add user login functionality"
    exit 1
fi
EOF

chmod +x .git/hooks/commit-msg

# Test commit message format
echo "Feature update" > test.txt
git add test.txt
# git commit -m "bad message"  # Should fail
git commit -m "feat(test): add test file"

# Clean up
rm debug_test.js test.txt
```

### Exercise 5: Enterprise Git Practices

#### 5.1 Git Flow Workflow

```bash
# Navigate to enterprise exercise
cd ../exercise-05-enterprise
git init
echo "# Enterprise Git Project" > README.md
git add README.md
git commit -m "chore: initial project setup"

# Initialize git flow (simulate with manual branches)
git checkout -b develop
git push origin develop  # If you have a remote

# Feature development
git checkout -b feature/user-authentication develop
echo "class AuthService:" > auth_service.py
echo "    def login(self, username, password):" >> auth_service.py
echo "        return True" >> auth_service.py
git add auth_service.py
git commit -m "feat(auth): implement basic login functionality"

echo "    def logout(self, session):" >> auth_service.py
echo "        pass" >> auth_service.py
git add auth_service.py
git commit -m "feat(auth): add logout functionality"

# Merge feature to develop
git checkout develop
git merge --no-ff feature/user-authentication
git branch -d feature/user-authentication

# Release preparation
git checkout -b release/1.0.0 develop
echo "VERSION = '1.0.0'" > version.py
git add version.py
git commit -m "chore(release): bump version to 1.0.0"

# Bug fix in release
echo "    # Fix: Validate input parameters" >> auth_service.py
git add auth_service.py
git commit -m "fix(auth): add input validation"

# Merge release to main and develop
git checkout main
git merge --no-ff release/1.0.0
git tag -a v1.0.0 -m "Release version 1.0.0"

git checkout develop
git merge --no-ff release/1.0.0
git branch -d release/1.0.0

# Hotfix on main
git checkout -b hotfix/1.0.1 main
echo "    # Hotfix: Security patch" >> auth_service.py
git add auth_service.py
git commit -m "fix(security): apply critical security patch"

echo "VERSION = '1.0.1'" > version.py
git add version.py
git commit -m "chore(hotfix): bump version to 1.0.1"

# Merge hotfix to main and develop
git checkout main
git merge --no-ff hotfix/1.0.1
git tag -a v1.0.1 -m "Hotfix version 1.0.1"

git checkout develop
git merge --no-ff hotfix/1.0.1
git branch -d hotfix/1.0.1
```

#### 5.2 Code Review and Quality Gates

```bash
# Simulate pull request workflow
git checkout -b feature/user-profile develop

# Create comprehensive feature
mkdir -p src/models src/services src/tests
echo "class UserProfile:" > src/models/user_profile.py
echo "    def __init__(self, user_id, name, email):" >> src/models/user_profile.py
echo "        self.user_id = user_id" >> src/models/user_profile.py
echo "        self.name = name" >> src/models/user_profile.py
echo "        self.email = email" >> src/models/user_profile.py

echo "from models.user_profile import UserProfile" > src/services/profile_service.py
echo "" >> src/services/profile_service.py
echo "class ProfileService:" >> src/services/profile_service.py
echo "    def create_profile(self, user_data):" >> src/services/profile_service.py
echo "        return UserProfile(**user_data)" >> src/services/profile_service.py

echo "import unittest" > src/tests/test_profile.py
echo "from services.profile_service import ProfileService" >> src/tests/test_profile.py
echo "" >> src/tests/test_profile.py
echo "class TestProfileService(unittest.TestCase):" >> src/tests/test_profile.py
echo "    def test_create_profile(self):" >> src/tests/test_profile.py
echo "        service = ProfileService()" >> src/tests/test_profile.py
echo "        profile = service.create_profile({'user_id': 1, 'name': 'Test', 'email': 'test@example.com'})" >> src/tests/test_profile.py
echo "        self.assertEqual(profile.name, 'Test')" >> src/tests/test_profile.py

# Stage all changes
git add .
git commit -m "feat(profile): implement user profile management

- Add UserProfile model with basic properties
- Add ProfileService for profile operations
- Add unit tests for profile creation
- Follow MVC architecture pattern

Resolves: #123
Reviewed-by: @senior-dev"

# Simulate code review feedback
echo "    def update_profile(self, user_id, updates):" >> src/services/profile_service.py
echo "        # TODO: Implement profile update logic" >> src/services/profile_service.py
echo "        pass" >> src/services/profile_service.py

git add src/services/profile_service.py
git commit -m "feat(profile): add profile update functionality

Address review feedback:
- Add update_profile method
- Prepare for profile modification features"

# Final commit with documentation
echo "# User Profile Management" > src/docs/profile_api.md
echo "" >> src/docs/profile_api.md
echo "## Overview" >> src/docs/profile_api.md
echo "The ProfileService provides user profile management capabilities." >> src/docs/profile_api.md
echo "" >> src/docs/profile_api.md
echo "## Methods" >> src/docs/profile_api.md
echo "- create_profile(user_data): Create new user profile" >> src/docs/profile_api.md
echo "- update_profile(user_id, updates): Update existing profile" >> src/docs/profile_api.md

git add src/docs/profile_api.md
git commit -m "docs(profile): add API documentation

- Document ProfileService methods
- Add usage examples
- Include API reference"

# Merge feature to develop
git checkout develop
git merge --no-ff feature/user-profile -m "Merge feature/user-profile into develop

Complete user profile management implementation including:
- User profile model and service
- Unit tests and documentation
- Code review feedback addressed

Co-authored-by: @reviewer <reviewer@company.com>"

git branch -d feature/user-profile
```

#### 5.3 Repository Maintenance and Optimization

```bash
# Clean up repository
git gc --aggressive --prune=now

# Check repository size
du -sh .git

# Remove untracked files
git clean -fd

# Verify repository integrity
git fsck

# View repository statistics
git count-objects -v

# Find large files in history
git rev-list --objects --all | \
    git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' | \
    sed -n 's/^blob //p' | \
    sort --numeric-sort --key=2 | \
    tail -10

# Archive old branches
git for-each-ref --format='%(refname:short) %(committerdate)' refs/heads | \
    sort -k2 | \
    head -5

# Create archive branch for old features
git checkout -b archive/old-features main~10
git checkout main

# Backup repository
cd ..
git clone --bare exercise-05-enterprise enterprise-backup.git

# Return to working directory
cd exercise-05-enterprise
```

---

## ✅ Verification Tests

### Test Your Git Knowledge

```bash
# Create test repository
mkdir git-verification-test
cd git-verification-test
git init

# Test 1: Basic Operations
echo "# Git Mastery Test" > README.md
git add README.md
git commit -m "feat: initial commit"

# Verify: Can you create a feature branch and switch to it?
git checkout -b feature/test
echo "Test content" > test.txt
git add test.txt
git commit -m "feat: add test file"

# Test 2: Merge and Conflict Resolution
git checkout main
echo "Main content" > test.txt
git add test.txt
git commit -m "feat: add main content"

# This should create a conflict
git merge feature/test
# Resolve the conflict manually
echo "Merged content from both branches" > test.txt
git add test.txt
git commit -m "fix: resolve merge conflict"

# Test 3: Advanced Operations
git stash
echo "Stashed work" >> README.md
git stash pop

# Test 4: Tagging
git tag -a v1.0.0 -m "First release"

# Test 5: History Management
git log --oneline --graph

echo "Git verification tests completed!"
echo "If all commands executed without errors, you've mastered Git!"
```

### Git Command Reference Card

```bash
# Essential Git Commands Quick Reference

# Repository Setup
git init                    # Initialize repository
git clone <url>             # Clone repository
git config --global user.name "Name"  # Set username

# Basic Operations
git status                  # Check status
git add <file>              # Stage file
git add .                   # Stage all files
git commit -m "message"     # Commit with message
git log                     # View history

# Branching
git branch                  # List branches
git branch <name>           # Create branch
git checkout <branch>       # Switch branch
git checkout -b <branch>    # Create and switch
git merge <branch>          # Merge branch
git branch -d <branch>      # Delete branch

# Remote Operations
git remote add origin <url> # Add remote
git push origin <branch>    # Push to remote
git pull origin <branch>    # Pull from remote
git fetch                   # Fetch changes

# Undoing Changes
git checkout -- <file>      # Discard changes
git reset HEAD <file>       # Unstage file
git reset --soft HEAD~1     # Undo last commit (keep changes)
git reset --hard HEAD~1     # Undo last commit (discard changes)

# Advanced Operations
git stash                   # Stash changes
git stash pop               # Apply stashed changes
git rebase <branch>         # Rebase onto branch
git cherry-pick <commit>    # Apply specific commit
git tag <tagname>           # Create tag

# Debugging and Information
git diff                    # Show changes
git diff --staged           # Show staged changes
git log --oneline           # Compact history
git log --graph             # Visual history
git blame <file>            # Show file annotations
git show <commit>           # Show commit details
```

---

## 🏆 Enterprise Challenge: Complete Git Workflow

```bash
# Complete Git workflow challenge
echo "=== GIT MASTERY CHALLENGE ==="
echo "Complete the following enterprise Git workflow:"

echo "1. Initialize repository with proper structure"
echo "2. Implement Git Flow workflow"
echo "3. Create feature branches with proper naming"
echo "4. Handle merge conflicts professionally"
echo "5. Tag releases and manage hotfixes"
echo "6. Set up Git hooks for quality gates"
echo "7. Document all processes"

echo ""
echo "Success criteria:"
echo "- ✅ Proper commit message format"
echo "- ✅ Clean branch history"
echo "- ✅ No merge conflicts in main"
echo "- ✅ Proper tagging strategy"
echo "- ✅ Working Git hooks"
echo "- ✅ Complete documentation"

# Run verification
if [ -d ".git" ] && [ -f "README.md" ] && git tag | grep -q "v"; then
    echo ""
    echo "🎉 Git Mastery Challenge PASSED!"
    echo "You've demonstrated professional Git skills!"
else
    echo ""
    echo "❌ Challenge incomplete. Review the exercises above."
fi
```

---

## 💡 Professional Tips

### Git Best Practices

1. **Commit Messages**
   - Use conventional commit format: `type(scope): description`
   - Keep first line under 50 characters
   - Use present tense: "Add feature" not "Added feature"

2. **Branching Strategy**
   - Use descriptive branch names: `feature/user-authentication`
   - Keep branches small and focused
   - Delete branches after merging

3. **Collaboration**
   - Pull before pushing
   - Use pull requests for code review
   - Test changes before committing

4. **Repository Hygiene**
   - Use `.gitignore` appropriately
   - Don't commit sensitive data
   - Regular repository cleanup

### Common Git Workflows

- **GitHub Flow**: Simple, continuous deployment
- **Git Flow**: Structured, release-based development
- **GitLab Flow**: Environment-based deployments
- **Forking Workflow**: Open source collaboration

### Troubleshooting Common Issues

```bash
# Accidentally committed to wrong branch
git reset --soft HEAD~1
git stash
git checkout correct-branch
git stash pop

# Remove file from Git but keep locally
git rm --cached <file>

# Change last commit message
git commit --amend -m "New message"

# Restore deleted file
git checkout HEAD~1 -- <file>

# Find when bug was introduced
git bisect start
git bisect bad
git bisect good <commit>
```

---

*Master professional Git version control! 🚀*
