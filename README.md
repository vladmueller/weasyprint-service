# Readme

## Build & Start

```
docker compose up -d --build
```

## Swagger UI

```
http://localhost:8080/docs
```

## Test mit curl in PowerShell

```powershell
$body = @{
    html = "<h1>Hello PDF</h1><p>Test von WeasyPrint</p>"
} | ConvertTo-Json

curl.exe -X POST http://localhost:8080/render `
  -H "Content-Type: application/json" `
  -d $body `
  --output test.pdf
```

## Image nach Container Registry pushen

```bash
docker login ghcr.io -u vladmueller
make docker-push
```

## WeasyPrint Service in Docker Compose verwenden

```yaml
weasyprint:
  image: ghcr.io/vladmueller/weasyprint-service:latest
  restart: always
```

### Update WeasyPrint Service

```bash
sudo docker compose pull weasyprint
sudo docker compose up -d weasyprint
```
