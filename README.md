# Collaborative Python Project: Store & HR System

A simple 2-file collaborative project to learn Git workflows.

## 📁 Project Files

- **`rh.py`** - Human Resources System (Created by Student 1)
  - Manage employees
  - Track salaries and payroll
  
- **`store.py`** - Store Management System (Created by Student 2)
  - Manage inventory
  - Track sales
  - Budget management

## 🚀 Quick Start

### Both Students: Clone the Repository

```bash
git clone https://github.com/AchrafAazza/DEV-Test-Repo.git
cd DEV-Test-Repo
```

### Configure Git (Do once per computer)

```bash
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

## 🧪 Run the Project

**Test rh.py (HR System):**
```bash
python rh.py
```

**Test store.py (Store System):**
```bash
python store.py
```

## 👥 Collaboration

### Student 1: Edit `rh.py`
```bash
git checkout -b feature/add-hr-features
# Edit rh.py
git add rh.py
git commit -m "feat: add HR features"
git push origin feature/add-hr-features
```

### Student 2: Edit `store.py`
```bash
git checkout -b feature/add-store-features
# Edit store.py
git add store.py
git commit -m "feat: add store features"
git push origin feature/add-store-features
```

### Merge to Main
```bash
git checkout main
git pull origin main
git merge feature/your-branch-name
git push origin main
```

## 📝 Commit Messages

```
feat: add new feature
fix: fix a bug
docs: update documentation
test: add tests
```

Example:
```bash
git commit -m "feat: add employee salary update function"
```

## ⚠️ Avoid Conflicts

**Always pull before starting:**
```bash
git checkout main
git pull origin main
```

**Use separate branches:**
```bash
git checkout -b feature/your-feature-name
```

## 🆘 Git Cheat Sheet

```bash
# See changes
git status

# See history
git log --oneline

# Create branch
git checkout -b feature/name

# Switch branch
git checkout main

# Merge branch
git merge feature/name

# Pull latest
git pull origin main

# Push changes
git push origin feature/name
```

## 🎯 Project Goals

- Learn Git workflows
- Understand collaboration
- Practice commits and branches
- Experience CI/CD (automated checks)

Happy coding! 🚀
