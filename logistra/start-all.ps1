# LOGISTRA Startup Script

Write-Host "Starting LOGISTRA System..." -ForegroundColor Cyan

# Create logs directory
if (-not (Test-Path "$PWD\logs")) {
    New-Item -ItemType Directory -Force -Path "$PWD\logs" | Out-Null
}

$MVN_PATH = "$PWD\.maven\apache-maven-3.9.6\bin\mvn.cmd"

if (-not (Test-Path "api-gateway\target\api-gateway-1.0.0.jar")) {
    Write-Host "Building Maven backend..." -ForegroundColor Yellow
    & $MVN_PATH clean package -DskipTests
} else {
    Write-Host "Executable JARs found, starting microservices immediately..." -ForegroundColor Green
}

Write-Host "Starting API Gateway (port 8080)..." -ForegroundColor Yellow
Start-Process -FilePath "java" -ArgumentList "-jar", "$PWD\api-gateway\target\api-gateway-1.0.0.jar" -WorkingDirectory $PWD -RedirectStandardOutput "$PWD\logs\api-gateway.log" -RedirectStandardError "$PWD\logs\api-gateway-err.log"

Write-Host "Starting Auth Service (port 8081)..." -ForegroundColor Yellow
Start-Process -FilePath "java" -ArgumentList "-jar", "$PWD\auth-service\target\auth-service-1.0.0.jar" -WorkingDirectory $PWD -RedirectStandardOutput "$PWD\logs\auth-service.log" -RedirectStandardError "$PWD\logs\auth-service-err.log"

Write-Host "Starting Product Service (port 8082)..." -ForegroundColor Yellow
Start-Process -FilePath "java" -ArgumentList "-jar", "$PWD\product-service\target\product-service-1.0.0.jar" -WorkingDirectory $PWD -RedirectStandardOutput "$PWD\logs\product-service.log" -RedirectStandardError "$PWD\logs\product-service-err.log"

Write-Host "Starting Inventory Service (port 8083)..." -ForegroundColor Yellow
Start-Process -FilePath "java" -ArgumentList "-jar", "$PWD\inventory-service\target\inventory-service-1.0.0.jar" -WorkingDirectory $PWD -RedirectStandardOutput "$PWD\logs\inventory-service.log" -RedirectStandardError "$PWD\logs\inventory-service-err.log"

Write-Host "Starting Order Service (port 8084)..." -ForegroundColor Yellow
Start-Process -FilePath "java" -ArgumentList "-jar", "$PWD\order-service\target\order-service-1.0.0.jar" -WorkingDirectory $PWD -RedirectStandardOutput "$PWD\logs\order-service.log" -RedirectStandardError "$PWD\logs\order-service-err.log"

Write-Host "Starting Frontend (port 5173)..." -ForegroundColor Yellow
Push-Location frontend
Start-Process -FilePath "npm.cmd" -ArgumentList "run", "dev" -WorkingDirectory "$PWD" -RedirectStandardOutput "..\logs\frontend.log" -RedirectStandardError "..\logs\frontend-err.log"
Pop-Location

Write-Host "System started! Services are booting up in the background." -ForegroundColor Green
Write-Host "Frontend will be available at http://localhost:5173"
Write-Host "API Gateway available at http://localhost:8080"

Write-Host "Keeping script alive to prevent process termination..."
while($true) {
    Start-Sleep -Seconds 3600
}
