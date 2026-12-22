# 👥 Collaboration Guide for Students

## Setup Instructions for Both Students

### Student 1 (Python API Lead)

```bash
git clone https://github.com/AchrafAazza/DEV-Test-Repo.git
cd DEV-Test-Repo/python-api
pip install -r requirements.txt
python run.py
```

### Student 2 (PHP API Lead)

```bash
git clone https://github.com/AchrafAazza/DEV-Test-Repo.git
cd DEV-Test-Repo/php-api
php -S localhost:8000 -t public
```

## 🔄 Workflow Example

### Day 1: Initial Setup
Both students clone and set up their environments.

### Day 2: First Changes

**Student 1 (Python)**
```bash
git checkout -b feature/user-endpoints
# Edit python-api/app/routes/users.py
git add .
git commit -m "feat: add user endpoint with filtering"
git push origin feature/user-endpoints
# Create PR on GitHub or directly merge
```

**Student 2 (PHP)**
```bash
git checkout -b feature/product-endpoints
# Edit php-api/public/index.php
git add .
git commit -m "feat: add product listing endpoint"
git push origin feature/product-endpoints
# Create PR on GitHub or directly merge
```

### Both Students: Pull Latest Changes
```bash
git checkout main
git pull origin main
# Now you have both changes!
```

## ⚠️ Handling Merge Conflicts

If you try to push and get a conflict:

```bash
# Pull the latest changes
git pull origin main

# Fix any conflicts in your editor
# Then:
git add .
git commit -m "fix: resolve merge conflict"
git push origin feature/your-branch
```

## 📊 Tracking Progress

Use GitHub's project board or issues to track tasks:
- Student 1: Implement X, Y, Z for Python API
- Student 2: Implement A, B, C for PHP API
- Both: Set up tests and documentation

## 🧪 Testing Together

```bash
# Terminal 1: Run Python API
cd python-api
python run.py

# Terminal 2: Run PHP API
cd php-api
php -S localhost:8000 -t public

# Terminal 3: Test both APIs
curl http://localhost:5000/api/users
curl http://localhost:8000/?endpoint=users
```

## ✅ Before Pushing

Checklist:
- [ ] Code is tested locally
- [ ] No sensitive data committed
- [ ] Meaningful commit message
- [ ] Latest main branch pulled
- [ ] Code follows project structure

## 🆘 Common Issues

**"error: Your local changes would be overwritten by merge"**
```bash
git stash          # Save your changes
git pull origin main
git stash pop      # Get your changes back
```

**"error: failed to push"**
```bash
git pull origin main
# Fix any conflicts
git push origin feature/your-branch
```

**Want to undo last commit**
```bash
git reset HEAD~1   # Undo last commit, keep changes
git add .
git commit -m "new message"
```

## 📞 Communication

- Use commit messages to communicate
- Use GitHub issues/discussions for ideas
- Share screen when debugging together
- Code review each other's PRs

Happy coding! 🚀
