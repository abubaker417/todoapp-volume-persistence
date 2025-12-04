# Create volume
docker volume create todos

# Build
docker build -t todoapp .

# Run with volume
docker run -td -p 5000:5000 -v todos:/data --name todo todoapp

# Add some todos
curl -X POST http://localhost:5000/todos -H "Content-Type: application/json" -d '{"task":"Learn Docker"}'
curl -X POST http://localhost:5000/todos -H "Content-Type: application/json" -d '{"task":"Build apps"}'

# See todos
curl http://localhost:5000/todos

# Kill container
docker rm -f todo

# Start new one with same volume
docker run -td -p 5000:5000 -v todos:/data --name todo2 todoapp

# Check - todos are still there!
curl http://localhost:5000/todos
