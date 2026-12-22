# Collaborative Backend Project

A collaborative learning project with Python (Flask) and PHP backends, complete with CI/CD pipeline.

## 📁 Project Structure

```
├── python-api/          # Flask REST API
├── php-api/             # PHP REST API
├── .github/workflows/   # CI/CD pipelines
└── README.md
```

## 🚀 Getting Started

### Both Students: Clone the Repository

```bash
git clone https://github.com/AchrafAazza/DEV-Test-Repo.git
cd DEV-Test-Repo
```

### Python API Setup (Student 1 or Both)

```bash
cd python-api
pip install -r requirements.txt
python run.py
# Server runs on http://localhost:5000
```

### PHP API Setup (Student 2 or Both)

```bash
cd php-api
# Using PHP built-in server
php -S localhost:8000 -t public
# Server runs on http://localhost:8000
```

## 👥 Collaboration Guidelines

### For Both Students:

1. **Always pull before you start working**
   ```bash
   git pull origin main
   ```

2. **Create feature branches**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make small commits**
   ```bash
   git add .
   git commit -m "feat: add new endpoint or feature"
   ```

4. **Push your changes**
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Create Pull Request on GitHub** (optional but recommended)

6. **Merge to main after review**
   ```bash
   git checkout main
   git pull origin main
   git merge feature/your-feature-name
   git push origin main
   ```

## 🔄 CI/CD Pipeline

GitHub Actions automatically:
- ✅ Runs tests on every push
- ✅ Checks code syntax
- ✅ Validates Python and PHP code

View results in the **Actions** tab on GitHub.

## 📝 Commit Message Format

```
feat:   New feature
fix:    Bug fix
docs:   Documentation
style:  Code style changes
test:   Test additions
ci:     CI/CD changes
```

Example: `git commit -m "feat: add user authentication endpoint"`

## 🤝 Working Together

| Student | Recommended Focus |
|---------|------------------|
| Student 1 | Python API (Flask) |
| Student 2 | PHP API |
| Both | Testing, CI/CD, Documentation |

## 📌 Important Notes

- Always communicate about which file you're editing
- Use feature branches to avoid conflicts
- Pull before pushing
- Keep commits small and focused
- Test locally before pushing

## 🔗 Useful Links

- [Git Guide](https://git-scm.com/doc)
- [GitHub Collaboration](https://docs.github.com/en/github/collaborating-with-pull-requests)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [PHP Documentation](https://www.php.net/manual/en/)
