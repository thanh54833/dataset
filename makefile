

p_c:
	git pull && git add --all && git commit -m "update" && git push

dev:
	python3 -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

install:
	pip install -r requirements.txt

d_u:
	docker compose up -d

d_d:
	docker compose down

d_f:
	docker compose up --build --force-recreate	

kill:
	lsof -ti:8000 | xargs kill -9 2>/dev/null || true