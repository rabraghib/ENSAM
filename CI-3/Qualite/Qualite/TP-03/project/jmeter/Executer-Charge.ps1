param(
    [Parameter(Mandatory)]
    [string]$JMeter,

    [string]$Destination = (Join-Path $PSScriptRoot ("executions/" + (Get-Date -Format 'yyyyMMdd-HHmmss-fff')))
)

$ErrorActionPreference = 'Stop'
$jmeterExe = (Get-Command -Name $JMeter -CommandType Application).Source
$plan = Join-Path $PSScriptRoot 'produits.jmx'
$url = 'http://localhost:8080/api/produits'
$verification = Invoke-WebRequest -Uri $url -TimeoutSec 5
if ($verification.StatusCode -ne 200 -or $verification.Headers['Content-Type'] -notmatch 'application/json') {
    throw "L'API n'a pas répondu avec un résultat JSON HTTP 200 ($url)."
}

# Chaque exécution conserve ses propres JTL et rapports HTML.
$dossier = (New-Item -ItemType Directory -Path $Destination).FullName
$profils = @(
    @{ Utilisateurs = 50; Rampe = 10 },
    @{ Utilisateurs = 200; Rampe = 2 }
)

foreach ($profil in $profils) {
    $utilisateurs = $profil.Utilisateurs
    $rapport = Join-Path $dossier "html-$utilisateurs"
    $jtl = Join-Path $dossier "$utilisateurs.jtl"
    $journal = Join-Path $dossier "jmeter-$utilisateurs.log"
    $options = @(
        '-n', '-t', $plan, "-Jutilisateurs=$utilisateurs", "-Jrampe=$($profil.Rampe)",
        '-Jjmeter.save.saveservice.output_format=csv',
        '-Jaggregate_rpt_pct1=90', '-Jaggregate_rpt_pct2=95', '-Jaggregate_rpt_pct3=99',
        '-l', $jtl, '-j', $journal, '-e', '-o', $rapport
    )

    & $jmeterExe @options
    if ($LASTEXITCODE -ne 0) {
        throw "JMeter a échoué pour $utilisateurs utilisateurs. Consulter $journal"
    }

    $statistiques = Get-Content -LiteralPath (Join-Path $rapport 'statistics.json') -Raw | ConvertFrom-Json
    $total = $statistiques.Total
    if ($total.sampleCount -ne ($utilisateurs * 10)) {
        throw "Nombre de requêtes inattendu pour $utilisateurs utilisateurs ($($total.sampleCount))."
    }
    $total | Select-Object sampleCount,errorCount,meanResTime,medianResTime,pct1ResTime,pct2ResTime,pct3ResTime,throughput |
        Format-List | Out-Host
    Write-Host "Rapport HTML $(Join-Path $rapport 'index.html')"
}
