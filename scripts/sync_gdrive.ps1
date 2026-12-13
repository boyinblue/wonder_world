param(
    [string]$LocalPath = "C:\Users\user\Documents\Projects\wonder_world",
    [string]$RemotePath = "gdrive:[Projects]/wonder_world",
    [string]$Mode = "copy", # copy | sync | bisync
    [string]$Direction = "", # local-to-remote | remote-to-local
    [string]$RelativePath = "",
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

$operationLocalPath = $LocalPath
$operationRemotePath = $RemotePath

if ($Mode -in @("copy", "sync") -and [string]::IsNullOrWhiteSpace($Direction)) {
    Write-Host "Select the source side:"
    Write-Host "1. Local (upload to remote)"
    Write-Host "2. Remote (download to local)"
    switch (Read-Host "Enter 1 or 2") {
        "1" { $Direction = "local-to-remote" }
        "2" { $Direction = "remote-to-local" }
        default {
            Write-Host "No valid direction selected; operation cancelled." -ForegroundColor Yellow
            return
        }
    }
}

if ($PSBoundParameters.Count -eq 0) {
    $RelativePath = Read-Host "Enter a file/folder path relative to the project (use . for the entire project)"
    if ([string]::IsNullOrWhiteSpace($RelativePath)) {
        Write-Host "No path selected; operation cancelled." -ForegroundColor Yellow
        return
    }
}

if (-not [string]::IsNullOrWhiteSpace($RelativePath) -and $RelativePath -ne ".") {
    $relativeRemotePath = $RelativePath -replace '\\', '/'
    $operationLocalPath = Join-Path $LocalPath $RelativePath
    $operationRemotePath = "$($RemotePath.TrimEnd('/'))/$relativeRemotePath"
}

Write-Host "1. Deduplicating remote files on $operationRemotePath (keeping newest)..." -ForegroundColor Cyan
$dedupeArgs = @("dedupe", "--dedupe-mode", "newest", "--exclude", ".git/**")
if ($DryRun) { $dedupeArgs += "--dry-run" }
$dedupeArgs += $operationRemotePath
& rclone @dedupeArgs

Write-Host "2. Running rclone $Mode between '$operationLocalPath' and '$operationRemotePath' (excluding .git/**)..." -ForegroundColor Cyan
$commonArgs = @("--exclude", ".git/**", "--exclude", ".tmp.driveupload/**", "--progress")
if ($DryRun) { $commonArgs += "--dry-run" }

switch ($Mode.ToLower()) {
    "copy" {
        if ($Direction -eq "local-to-remote") {
            & rclone copy $operationLocalPath $operationRemotePath @commonArgs
        } elseif ($Direction -eq "remote-to-local") {
            & rclone copy $operationRemotePath $operationLocalPath @commonArgs
        } else {
            throw "Unsupported Direction: $Direction. Use local-to-remote or remote-to-local."
        }
    }
    "sync" {
        if ($Direction -eq "local-to-remote") {
            & rclone sync $operationLocalPath $operationRemotePath @commonArgs
        } elseif ($Direction -eq "remote-to-local") {
            & rclone sync $operationRemotePath $operationLocalPath @commonArgs
        } else {
            throw "Unsupported Direction: $Direction. Use local-to-remote or remote-to-local."
        }
    }
    "bisync" {
        & rclone bisync $operationLocalPath $operationRemotePath @commonArgs
    }
    default {
        throw "Unsupported Mode: $Mode. Use copy, sync, or bisync."
    }
}

Write-Host "Done." -ForegroundColor Green
