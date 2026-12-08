param(
    [switch]$CreateShortcut,
    [switch]$CheckOnly
)

# Keep existing Desktop shortcuts working after moving the application.
& (Join-Path $PSScriptRoot 'chuong_trinh\launch.ps1') @PSBoundParameters
exit $LASTEXITCODE
