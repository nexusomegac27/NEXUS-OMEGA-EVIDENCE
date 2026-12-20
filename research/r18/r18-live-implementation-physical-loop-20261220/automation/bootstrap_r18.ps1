param(
  [string]$Repository = "https://github.com/nexusomegac27/NEXUS-OMEGA-EVIDENCE.git",
  [string]$Ref = "main",
  [string]$Destination = "NEXUS_OMEGA_R18_WORK"
)

$ErrorActionPreference = "Stop"
$PackagePath = "research/r18/r18-live-implementation-physical-loop-20261220"

if (Test-Path -LiteralPath $Destination) {
  throw "Destination already exists: $Destination"
}

git clone --filter=blob:none --no-checkout $Repository $Destination
Push-Location $Destination
try {
  git sparse-checkout init --cone
  git sparse-checkout set $PackagePath scripts schema tests .github/workflows
  git checkout $Ref
  $Head = (git rev-parse HEAD).Trim()
  if (-not $Head) { throw "Unable to resolve Git HEAD" }
  Set-Content -LiteralPath "R18_RESOLVED_GIT_HEAD.txt" -Value $Head -Encoding ascii
  Push-Location $PackagePath
  try {
    Get-Content -LiteralPath "SHA256SUMS.txt" | ForEach-Object {
      if ($_ -match '^([0-9a-f]{64})  (.+)$') {
        $Expected = $Matches[1]
        $File = $Matches[2]
        $Actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $File).Hash.ToLowerInvariant()
        if ($Actual -ne $Expected) { throw "SHA256 mismatch: $File" }
      }
    }
  } finally {
    Pop-Location
  }
  Write-Host "R18 package verified at commit $Head"
} finally {
  Pop-Location
}

