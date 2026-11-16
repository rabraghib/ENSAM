$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    1..2 | ForEach-Object {
        & pdflatex -interaction=nonstopmode -halt-on-error main.tex | Out-Null
        if ($LASTEXITCODE -ne 0) { throw 'Compilation LaTeX echouee : consulter main.log.' }
    }
    Copy-Item -LiteralPath main.pdf -Destination TP-08_SonarQube_Rabya_RAGHIB.pdf
    Write-Host 'Compte rendu compile.'
} finally { Pop-Location }
