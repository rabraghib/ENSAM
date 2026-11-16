$ErrorActionPreference = 'Stop'
$project = Join-Path $PSScriptRoot 'samples/GestionComptesAvantCorrectionsCodeSmells'
$reports = Get-ChildItem (Join-Path $project 'target/surefire-reports/TEST-*.xml')
$totals = @{ tests=0; failures=0; errors=0; skipped=0 }
foreach ($file in $reports) {
    [xml]$report = Get-Content $file.FullName
    foreach ($key in @('tests','failures','errors','skipped')) {
        $totals[$key] += [int]$report.testsuite.GetAttribute($key)
    }
    Write-Host "$($report.testsuite.name) : $($report.testsuite.tests) tests, $($report.testsuite.failures) echecs, $($report.testsuite.errors) erreurs"
}
if ($totals.tests -ne 13 -or $totals.failures -or $totals.errors -or $totals.skipped) { throw 'Bilan JUnit inattendu.' }
Write-Host "TOTAL : $($totals.tests) tests, $($totals.failures) echecs, $($totals.errors) erreurs, $($totals.skipped) ignores"
[xml]$jacoco = Get-Content (Join-Path $project 'target/site/jacoco/jacoco.xml')
foreach ($kind in @('LINE','BRANCH')) {
    $counter = $jacoco.report.counter | Where-Object { $_.type -eq $kind }
    if (!$counter -or [int]$counter.missed -ne 0 -or [int]$counter.covered -eq 0) { throw "Couverture $kind incomplete." }
    Write-Host "JaCoCo $kind : $($counter.covered) couverts, $($counter.missed) non couverts = 100 %"
}
$log = Join-Path $PSScriptRoot 'report/preuves/execution-03-final.txt'
if (!(Select-String -LiteralPath $log -Pattern '\[INFO\] BUILD SUCCESS' -Quiet)) { throw 'BUILD SUCCESS absent du dernier journal.' }
Get-Content $log | Select-String -Pattern 'Tests run: 13|ANALYSIS SUCCESSFUL|BUILD SUCCESS' | ForEach-Object { Write-Host $_.Line }
Write-Host "Rapport : $project/target/site/jacoco/index.html"
