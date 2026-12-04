# 9. Complete mini DevOps project: code → GitHub → tests → Docker

This combines the main ideas:
1. Write a tiny Python app.
2. Test it locally.
3. Save it with Git.
4. Push it to GitHub.
5. GitHub Actions runs tests automatically.
6. Docker builds and runs the same app in a container.

## Run locally
```bash
python -m pip install -r requirements.txt
python app.py
```
Open `http://localhost:5000`.

## Run tests
```bash
python -m unittest
```

## Run with Docker
```bash
docker build -t devops-demo .
docker run --rm -p 5000:5000 devops-demo
```
Open `http://localhost:5000`.

## Upload to GitHub
Create an empty GitHub repository, then:
```bash
git init
git add .
git commit -m "Create DevOps demo"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the URL with your repository URL. The workflow under `.github/workflows/` runs on push.

## How the parts connect
- Git tracks changes.
- GitHub stores the repository.
- Actions automatically tests the code.
- Docker packages the application.
- Kubernetes can later run and manage multiple copies of the container.
