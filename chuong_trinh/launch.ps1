param(
    [switch]$CreateShortcut,
    [switch]$CheckOnly
)

$ErrorActionPreference = 'Stop'

try {
    $candidates = @(
        (Join-Path $PSScriptRoot '.venv\Scripts\python.exe'),
        (Join-Path $PSScriptRoot 'venv\Scripts\python.exe'),
        (Join-Path (Split-Path -Parent $PSScriptRoot) '.venv\Scripts\python.exe'),
        (Join-Path (Split-Path -Parent $PSScriptRoot) 'venv\Scripts\python.exe')
    )
    if ($env:CONDA_PREFIX) {
        $candidates += Join-Path $env:CONDA_PREFIX 'python.exe'
    }
    $candidates += @(
        (Join-Path $env:USERPROFILE 'anaconda3\python.exe'),
        (Join-Path $env:USERPROFILE 'miniconda3\python.exe'),
        (Join-Path $env:LOCALAPPDATA 'anaconda3\python.exe'),
        (Join-Path $env:LOCALAPPDATA 'miniconda3\python.exe')
    )
    $candidates += @(Get-Command python.exe -All -ErrorAction SilentlyContinue |
        Select-Object -ExpandProperty Source)
    $candidates += @(Get-ChildItem -Path "$env:LOCALAPPDATA\Programs\Python\Python*\python.exe" -ErrorAction SilentlyContinue |
        Select-Object -ExpandProperty FullName)

    $pythonExe = $null
    $probe = "import importlib.util,sys; sys.exit(0 if all(importlib.util.find_spec(m) is not None for m in ('customtkinter','easyocr','PIL','tkinter','torch','torchvision','cv2','numpy')) else 1)"
    foreach ($candidate in ($candidates | Select-Object -Unique)) {
        # Bí danh của Microsoft Store có thể mở cửa hàng thay vì chạy Python.
        if ($candidate -like '*\Microsoft\WindowsApps\*' -or
            -not (Test-Path -LiteralPath $candidate -PathType Leaf)) { continue }
        & $candidate -B -c $probe 2>$null
        if ($LASTEXITCODE -eq 0) {
            $pythonExe = $candidate
            break
        }
    }
    if (-not $pythonExe) {
        throw 'Khong tim thay Python co du thu vien. Can cai easyocr, customtkinter va pillow vao moi truong Python truoc khi chay.'
    }

    $pythonWindowed = Join-Path (Split-Path -Parent $pythonExe) 'pythonw.exe'
    if (-not (Test-Path -LiteralPath $pythonWindowed -PathType Leaf)) {
        $pythonWindowed = $pythonExe
    }
    if ($CheckOnly) {
        Write-Output "Python: $pythonExe"
        Write-Output "Application: $(Join-Path $PSScriptRoot 'main.py')"
        exit 0
    }
    if ($CreateShortcut) {
        $desktop = [Environment]::GetFolderPath('Desktop')
        $shortcutPath = Join-Path $desktop 'ChainageTag.lnk'
        $shell = New-Object -ComObject WScript.Shell
        $shortcut = $shell.CreateShortcut($shortcutPath)
        if ((Test-Path -LiteralPath $shortcutPath) -and
            $shortcut.Description -ne 'ChainageTag - Doi ten anh hien truong') {
            throw "Shortcut khac da ton tai: $shortcutPath. Hay doi ten shortcut cu truoc khi tao lai."
        }
        $shortcut.TargetPath = "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe"
        # Thuộc tính shortcut của WScript có thể mất ký tự khi Windows dùng
        # thiết lập vùng cũ. Mã hóa lệnh để giữ nguyên đường dẫn tiếng Việt khi lưu/đọc.
        $launchCommand = "& '" + $PSCommandPath.Replace("'", "''") + "'"
        $encodedCommand = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($launchCommand))
        $shortcut.Arguments = '-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -EncodedCommand ' + $encodedCommand
        $shortcut.WorkingDirectory = $env:SystemRoot
        $shortcut.Description = 'ChainageTag - Doi ten anh hien truong'
        $appIcon = Join-Path $PSScriptRoot 'assets\chainagetag.ico'
        if (Test-Path -LiteralPath $appIcon -PathType Leaf) {
            # Lưu biểu tượng shortcut ngoài đường dẫn có dấu của dự án để
            # tương thích với WScript/Explorer khi Windows dùng thiết lập vùng cũ.
            $iconCacheDirectory = Join-Path $env:LOCALAPPDATA 'ChainageTag'
            [IO.Directory]::CreateDirectory($iconCacheDirectory) | Out-Null
            $iconCachePath = Join-Path $iconCacheDirectory 'chainagetag.ico'
            Copy-Item -LiteralPath $appIcon -Destination $iconCachePath -Force
            $shortcut.IconLocation = "$iconCachePath,0"
        } else {
            $shortcut.IconLocation = "$pythonWindowed,0"
        }
        $shortcut.Save()
        Write-Output "Da tao shortcut: $shortcutPath"
        exit 0
    }

    $bootstrap = Join-Path $PSScriptRoot 'launch_app.py'
    Start-Process -FilePath $pythonWindowed -ArgumentList @('-B', ('"' + $bootstrap + '"')) -WorkingDirectory $PSScriptRoot -WindowStyle Hidden
} catch {
    $detail = $_.Exception.Message
    if ($CheckOnly -or $CreateShortcut) {
        Write-Output "Loi: $detail"
    } else {
        Add-Type -AssemblyName System.Windows.Forms
        [System.Windows.Forms.MessageBox]::Show($detail, 'ChainageTag - Loi khoi dong') | Out-Null
    }
    exit 1
}
