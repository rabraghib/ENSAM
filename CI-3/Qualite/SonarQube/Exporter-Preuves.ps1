param(
    [Parameter(Mandatory=$true)][string]$Prefixe,
    [string]$ProjectKey = 'ExempleGestionComptes',
    [string]$Serveur = 'http://localhost:9000'
)
$ErrorActionPreference = 'Stop'
if (!$env:SONAR_TOKEN) { throw 'Definir SONAR_TOKEN dans cette session avant de continuer.' }
$headers = @{ Authorization = "Bearer $env:SONAR_TOKEN" }
$preuves = Join-Path $PSScriptRoot 'report/preuves'
New-Item -ItemType Directory -Force $preuves | Out-Null
$key = [uri]::EscapeDataString($ProjectKey)
$metrics = 'coverage,line_coverage,branch_coverage,lines_to_cover,uncovered_lines,conditions_to_cover,uncovered_conditions,tests,test_failures,test_errors,complexity,classes,functions,code_smells,bugs,vulnerabilities,security_hotspots,security_hotspots_reviewed,sqale_index,reliability_rating,duplicated_lines,duplicated_lines_density,alert_status'
$endpoints = @{
    mesures = "api/measures/component?component=$key&metricKeys=$metrics"
    issues = "api/issues/search?componentKeys=$key&ps=500&resolved=false"
    gate = "api/qualitygates/project_status?projectKey=$key"
    configuration = 'api/qualitygates/show?name=SchoolQualityGates'
}
foreach ($name in $endpoints.Keys) {
    $result = Invoke-RestMethod "$Serveur/$($endpoints[$name])" -Headers $headers
    $result | ConvertTo-Json -Depth 40 | Set-Content -Encoding utf8 (Join-Path $preuves "$Prefixe-$name.json")
}
Write-Host "Preuves enregistrees : $Prefixe"
