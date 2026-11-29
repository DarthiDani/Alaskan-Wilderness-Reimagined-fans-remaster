param(
    [ValidateSet('Install','Download')][string]$Mode = 'Install',
    [string]$RepoRoot,
    [string]$Commit
)
$ErrorActionPreference = 'Stop'
$Utf8 = New-Object System.Text.UTF8Encoding($false)
$ZipName = 'Alaskan-Wilderness-Reimagined.zip'
$RepoUrl = 'https://github.com/DarthiDani/Alaskan-Wilderness-Reimagined-fans-remaster'

function Download-Pack([string]$Root, [string]$Sha) {
    if ($Sha -notmatch '^[0-9a-f]{40}$') { throw 'Invalid Git commit SHA.' }
    $short = $Sha.Substring(0,12)
    $out = Join-Path $Root '.modpack-downloads'
    New-Item -ItemType Directory -Force -Path $out | Out-Null
    $dest = Join-Path $out $ZipName
    $stamp = Join-Path $out 'commit.txt'
    if ((Test-Path -LiteralPath $dest -PathType Leaf) -and
        (Test-Path -LiteralPath $stamp -PathType Leaf) -and
        ((Get-Content -LiteralPath $stamp -Raw).Trim() -eq $Sha)) {
        Write-Host "ZIP already current: $dest"
        return
    }
    $url = "$RepoUrl/releases/download/modpack-$short/$ZipName"
    $tmp = Join-Path $out ('.download-' + [guid]::NewGuid().ToString('N') + '.tmp')
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $ProgressPreference = 'SilentlyContinue'
    try {
        for ($i = 1; $i -le 24; $i++) {
            try {
                Invoke-WebRequest -Uri $url -UseBasicParsing -OutFile $tmp -TimeoutSec 120
                $archive = [IO.Compression.ZipFile]::OpenRead($tmp)
                try {
                    if ($null -eq $archive.GetEntry('manifest.json')) {
                        throw 'Downloaded archive has no CurseForge manifest.'
                    }
                } finally { $archive.Dispose() }
                if (Test-Path -LiteralPath $dest) {
                    [IO.File]::Replace($tmp, $dest, $null)
                } else {
                    [IO.File]::Move($tmp, $dest)
                }
                [IO.File]::WriteAllText($stamp, $Sha + [Environment]::NewLine, $Utf8)
                Write-Host "ZIP downloaded: $dest"
                return
            } catch {
                Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
                $response = $_.Exception.Response
                if ($null -eq $response -or [int]$response.StatusCode -ne 404 -or $i -eq 24) { throw }
                Write-Host "Waiting for GitHub Actions ($i/24)..."
                Start-Sleep -Seconds 5
            }
        }
    } finally {
        Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
    }
}

try {
    if ($Mode -eq 'Download') {
        Download-Pack $RepoRoot $Commit
        exit 0
    }

    $root = Split-Path -Parent $PSScriptRoot
    $gitDir = Join-Path $root '.git'
    if (-not (Test-Path -LiteralPath $gitDir -PathType Container)) {
        throw 'Run this installer from a normal GitHub Desktop clone of the modpack.'
    }

    $git = (Get-Command git.exe -ErrorAction SilentlyContinue | Select-Object -First 1).Source
    if (-not $git) {
        $desktop = Join-Path $env:LOCALAPPDATA 'GitHubDesktop'
        $git = Get-ChildItem -LiteralPath $desktop -Directory -Filter 'app-*' -ErrorAction SilentlyContinue |
            Sort-Object LastWriteTime -Descending |
            ForEach-Object { Join-Path $_.FullName 'resources\app\git\cmd\git.exe' } |
            Where-Object { Test-Path -LiteralPath $_ -PathType Leaf } |
            Select-Object -First 1
    }
    if (-not $git) { throw 'Git not found. Open GitHub Desktop or install Git for Windows.' }

    $remote = & $git -C $root remote get-url origin
    if ($LASTEXITCODE -ne 0 -or $remote -notmatch '^(https://github\.com/|git@github\.com:|ssh://git@github\.com/)DarthiDani/Alaskan-Wilderness-Reimagined-fans-remaster(\.git)?/?$') {
        throw 'This is not the expected modpack repository.'
    }
    $custom = & $git -C $root config --get core.hooksPath
    if ($LASTEXITCODE -eq 0) { throw "Custom Git hooks path is configured ($custom). Existing setup not modified." }
    $tracked = & $git -C $root ls-files -- .modpack-downloads
    if ($LASTEXITCODE -ne 0 -or $tracked) { throw 'Download folder already tracked by Git or Git error.' }
    $hooks = Join-Path $gitDir 'hooks'
    $localScript = Join-Path $gitDir 'modpack-zip-sync.ps1'
    $hook = @'
#!/bin/sh
# alaskan-modpack-zip-sync
if [ "$0" != "" ] && [ "$(basename "$0")" = "post-rewrite" ] && [ "$1" != "rebase" ]; then exit 0; fi
[ "$(git symbolic-ref --quiet --short HEAD)" = "main" ] || exit 0
sha=$(git rev-parse --verify refs/remotes/origin/main) || exit 0
root=$(git rev-parse --show-toplevel) || exit 0
gitdir=$(git rev-parse --absolute-git-dir) || exit 0
powershell.exe -NoLogo -NoProfile -NonInteractive -ExecutionPolicy Bypass -File "$gitdir/modpack-zip-sync.ps1" -Mode Download -RepoRoot "$root" -Commit "$sha" || echo "ZIP not updated. Run Instaluj-ZIP.bat to retry."
exit 0
'@
    $hook = $hook.Replace([string][char]13,'') + [char]10
    $hookPaths = @((Join-Path $hooks 'post-merge'), (Join-Path $hooks 'post-rewrite'))
    foreach ($path in $hookPaths) {
        if (Test-Path -LiteralPath $path) {
            $existing = [IO.File]::ReadAllText($path).Replace([string][char]13,'').TrimEnd()
            if ($existing -ne $hook.TrimEnd()) { throw "Existing hook not overwritten: $path" }
        }
    }

    New-Item -ItemType Directory -Force -Path $hooks | Out-Null
    New-Item -ItemType Directory -Force -Path (Join-Path $gitDir 'info') | Out-Null
    $exclude = Join-Path $gitDir 'info\exclude'
    if (-not (Test-Path -LiteralPath $exclude) -or -not ((Get-Content -LiteralPath $exclude) -contains '/.modpack-downloads/')) {
        [IO.File]::AppendAllText($exclude, [Environment]::NewLine + '/.modpack-downloads/' + [Environment]::NewLine, $Utf8)
    }
    Copy-Item -LiteralPath $PSCommandPath -Destination $localScript -Force
    foreach ($path in $hookPaths) { [IO.File]::WriteAllText($path, $hook, $Utf8) }

    Write-Host 'Automatic ZIP download installed for this clone.'
    $sha = & $git -C $root rev-parse --verify refs/remotes/origin/main
    if ($LASTEXITCODE -ne 0) { throw 'Run Fetch origin and then this installer again.' }
    Download-Pack $root $sha.Trim()
    exit 0
} catch {
    Write-Host ("ZIP sync: " + $_.Exception.Message) -ForegroundColor Yellow
    exit 1
}
