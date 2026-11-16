param(
    [ValidateSet('Avant','Corrections','Final')][string]$Etape = 'Final',
    [switch]$SansAnalyse,
    [string]$Serveur = 'http://localhost:9000'
)
$ErrorActionPreference = 'Stop'
$stages = @{
    Avant = @('versions/01-original', '1.0-avant', '01-original')
    Corrections = @('versions/02-corrections', '2.0-corrections', '02-corrections')
    Final = @('samples/GestionComptesAvantCorrectionsCodeSmells', '3.0-tests-complets', '03-final')
}
$stage = $stages[$Etape]
$project = Join-Path $PSScriptRoot $stage[0]
$wrapper = Join-Path $PSScriptRoot 'samples/GestionComptesAvantCorrectionsCodeSmells/mvnw.cmd'
$settings = Join-Path $PSScriptRoot 'settings.xml'
if (!$SansAnalyse -and !$env:SONAR_TOKEN) {
    # Le jeton reste en memoire : ni historique de commandes ni fichier du projet.
    $secret = Read-Host 'Jeton existant du projet ExempleGestionComptes' -AsSecureString
    $credential = [pscredential]::new('token', $secret)
    $env:SONAR_TOKEN = $credential.GetNetworkCredential().Password
}
$arguments = @('-B','-ntp','-f',(Join-Path $project 'pom.xml'),'-s',$settings,'clean','verify')
if (!$SansAnalyse) {
    $arguments += @('sonar:sonar', "-Dsonar.projectVersion=$($stage[1])", "-Dsonar.host.url=$Serveur",
        '-Dsonar.scanner.skipJreProvisioning=true','-Dsonar.scm.disabled=true')
}
$log = Join-Path $PSScriptRoot "report/preuves/execution-$($stage[2]).txt"
Push-Location $project
try {
    & $wrapper @arguments 2>&1 | Tee-Object -FilePath $log
    if ($LASTEXITCODE -ne 0) { throw "Maven a echoue (code $LASTEXITCODE). Consulter $log" }
    if (!$SansAnalyse) {
        $taskFile = Join-Path $project 'target/sonar/report-task.txt'
        $taskLine = Get-Content $taskFile | Where-Object { $_.StartsWith('ceTaskUrl=') }
        if (!$taskLine) { throw 'URL de traitement SonarQube absente.' }
        $taskUrl = $taskLine.Substring('ceTaskUrl='.Length)
        $headers = @{ Authorization = "Bearer $env:SONAR_TOKEN" }
        $deadline = (Get-Date).AddMinutes(3)
        do {
            $task = (Invoke-RestMethod $taskUrl -Headers $headers).task
            if ($task.status -in @('FAILED','CANCELED')) { throw "Traitement SonarQube : $($task.status)" }
            if ($task.status -eq 'SUCCESS') { break }
            Start-Sleep -Seconds 2
        } while ((Get-Date) -lt $deadline)
        if ($task.status -ne 'SUCCESS') { throw 'Traitement SonarQube trop long. Verifier Background Tasks.' }
        & (Join-Path $PSScriptRoot 'Exporter-Preuves.ps1') -Prefixe $stage[2] -Serveur $Serveur
        Write-Host "Analyse terminee. Ouvrir $Serveur/dashboard?id=ExempleGestionComptes"
        Write-Host 'BUILD SUCCESS valide le scanner. Le Quality Gate peut rester Failed : verifier ses conditions.'
    }
} finally { Pop-Location }
