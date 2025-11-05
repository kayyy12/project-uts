# project-uts
Simple Python todo-cli app for UTS project.

## Files
- app.py : simple CLI to add/list tasks (stores data in user's home `.todo_cli.json`)
- Dockerfile
- requirements.txt
- .github/workflows/ci.yml : GitHub Actions to build & test Docker image

## Usage (local)
1. Build image:
   ```
   docker build -t project-uts:latest .
   ```
2. Run add:
   ```
   docker run --rm -v "$HOME/.todo_cli.json":/root/.todo_cli.json project-uts:latest add "Belajar Docker"
   ```
3. Run list:
   ```
   docker run --rm -v "$HOME/.todo_cli.json":/root/.todo_cli.json project-uts:latest list
   ```

## Notes
- When running on Windows PowerShell, replace volume syntax with appropriate form:
  ```
  docker run --rm -v ${env:USERPROFILE}\\.todo_cli.json:/root/.todo_cli.json project-uts:latest list
  ```
