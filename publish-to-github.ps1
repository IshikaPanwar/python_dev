# Publish python-developer-portal to GitHub (IshikaPanwar)
# Prerequisites: GitHub CLI — run `gh auth login` once if not authenticated.

$ErrorActionPreference = "Stop"
$RepoRoot = $PSScriptRoot
Set-Location $RepoRoot

Write-Host "Checking GitHub CLI authentication..."
gh auth status
if ($LASTEXITCODE -ne 0) {
    Write-Host "Run: gh auth login"
    exit 1
}

$repoExists = $false
try {
    gh repo view IshikaPanwar/python-developer-portal 2>$null | Out-Null
    $repoExists = $true
} catch {
    $repoExists = $false
}

if (-not $repoExists) {
    Write-Host "Creating public repository python-developer-portal..."
    gh repo create python-developer-portal `
        --public `
        --description "Python 3.11 developer portal with beginner-friendly examples and DSA basics" `
        --source . `
        --remote origin
}

if (-not (git remote get-url origin 2>$null)) {
    git remote add origin https://github.com/IshikaPanwar/python-developer-portal.git
}

Write-Host "Pushing all branches..."
git push -u origin main python-setup hello-world dsa-basics algorithms

Write-Host "Done. Repository: https://github.com/IshikaPanwar/python-developer-portal"
