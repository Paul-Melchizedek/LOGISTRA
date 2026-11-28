$ErrorActionPreference = "Stop"

Write-Host "Downloading portable Apache Maven..." -ForegroundColor Cyan
$mavenUrl = "https://archive.apache.org/dist/maven/maven-3/3.9.6/binaries/apache-maven-3.9.6-bin.zip"
$zipPath = "$PWD\maven.zip"
$extractPath = "$PWD\.maven"

if (Test-Path $extractPath) {
    Remove-Item -Recurse -Force $extractPath
}

Invoke-WebRequest -Uri $mavenUrl -OutFile $zipPath

Write-Host "Extracting Maven..." -ForegroundColor Cyan
Expand-Archive -Path $zipPath -DestinationPath $extractPath -Force
Remove-Item $zipPath

Write-Host "Portable Maven successfully installed to $extractPath!" -ForegroundColor Green
