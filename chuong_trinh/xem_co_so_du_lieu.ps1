param([switch]$CheckOnly)

$ErrorActionPreference = 'Stop'
try {
    $databasePath = Join-Path $PSScriptRoot 'data\chainagetag.sqlite3'
    if (-not (Test-Path -LiteralPath $databasePath -PathType Leaf)) {
        throw "Khong tim thay co so du lieu: $databasePath"
    }
    $candidates = @(
        (Join-Path $env:ProgramFiles 'DB Browser for SQLite\DB Browser for SQLite.exe'),
        (Join-Path ${env:ProgramFiles(x86)} 'DB Browser for SQLite\DB Browser for SQLite.exe'),
        (Join-Path $env:LOCALAPPDATA 'Programs\DB Browser for SQLite\DB Browser for SQLite.exe')
    )
    $browserPath = $candidates | Where-Object {
        Test-Path -LiteralPath $_ -PathType Leaf
    } | Select-Object -First 1
    if (-not $browserPath) {
        throw 'Chua tim thay DB Browser for SQLite. Hay cai cong cu tu https://sqlitebrowser.org/dl/.'
    }
    if ($CheckOnly) {
        Write-Output "Viewer: $browserPath"
        Write-Output "Database: $databasePath"
        Write-Output 'Mode: read-only'
        exit 0
    }
    # Open visibly for the user to inspect and present the database.
    Start-Process -FilePath $browserPath -ArgumentList @('--read-only', ('"' + $databasePath + '"')) -WorkingDirectory $PSScriptRoot
} catch {
    Write-Output "Loi: $($_.Exception.Message)"
    exit 1
}
