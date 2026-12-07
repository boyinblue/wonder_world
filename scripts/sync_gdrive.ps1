param(
    [string]$LocalPath = "C:\Users\user\Documents\Projects\wonder_world",
    [string]$RemotePath = "gdrive:[Projects]/wonder_world",
    [string]$Mode = "copy", # copy | sync | bisync
    [string]$RelativePath = "",
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

$operationLocalPath = $LocalPath
$operationRemotePath = $RemotePath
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

if ($PSBoundParameters.Count -eq 0) {
    do {
        $direction = Read-Host "Choose copy direction: 1) remote -> local  2) local -> remote"
        if ($direction -notin @("1", "2")) {
            Write-Host "Enter 1 or 2." -ForegroundColor Yellow
        }
    } while ($direction -notin @("1", "2"))

    if ($direction -eq "1") {
        & rclone copy $operationRemotePath $operationLocalPath @commonArgs
    } else {
        & rclone copy $operationLocalPath $operationRemotePath @commonArgs
    }
} else {
    switch ($Mode.ToLower()) {
        "copy" {
            & rclone copy $operationRemotePath $operationLocalPath @commonArgs
        }
        "sync" {
            & rclone sync $operationRemotePath $operationLocalPath @commonArgs
        }
        "bisync" {
            & rclone bisync $operationLocalPath $operationRemotePath @commonArgs
        }
        default {
            throw "Unsupported Mode: $Mode. Use copy, sync, or bisync."
        }
    }
}

Write-Host "Done." -ForegroundColor Green
