$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
function Invoke-CheckedCommand {
    $program = $args[0]
    $parameters = $args[1..($args.Count-1)]
    & $program @parameters
    if ($LASTEXITCODE -ne 0) { throw "$program failed" }
}
if (!(Test-Path .venv/Scripts/python.exe)) { Invoke-CheckedCommand python -m venv .venv }
Invoke-CheckedCommand .venv/Scripts/python.exe -m pip install -r pipeline/requirements.txt
Invoke-CheckedCommand .venv/Scripts/python.exe -X utf8 pipeline/main.py
Invoke-CheckedCommand .venv/Scripts/python.exe -X utf8 pipeline/check.py
Set-Location web
if (!(Test-Path node_modules)) { Invoke-CheckedCommand npm.cmd ci }
Invoke-CheckedCommand npm.cmd run build
npm.cmd run preview
