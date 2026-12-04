# Gera uma copia do XML com os caminhos apontando para ESTA pasta (onde voce extraiu o PIRABEER_2026_FINAL).
# Nao altera nenhum arquivo de midia. Saida: 01_XML\PIRABEER_2026_AFTER_MOVIE_OFICIAL_V02_CAMINHO_LOCAL.xml
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$src  = Join-Path $root '01_XML\PIRABEER_2026_AFTER_MOVIE_OFICIAL_V02.xml'
$dst  = Join-Path $root '01_XML\PIRABEER_2026_AFTER_MOVIE_OFICIAL_V02_CAMINHO_LOCAL.xml'

# C:\Users\Nome\claude\PIRABEER_2026_FINAL  ->  C%3a/Users/Nome/claude/PIRABEER_2026_FINAL
$parts = ($root -replace '\\', '/').TrimEnd('/').Split('/')
$enc = ($parts | ForEach-Object { [uri]::EscapeDataString($_) }) -join '/'
$enc = ($enc -replace '%3A', '%3a') -replace '%23', '#'

$x = [IO.File]::ReadAllText($src, [Text.Encoding]::UTF8)
$x = $x.Replace('file://localhost/PIRABEER_2026_FINAL_V02/', "file://localhost/$enc/")
[IO.File]::WriteAllText($dst, $x, (New-Object Text.UTF8Encoding($false)))

# Confere se cada arquivo citado no XML existe na pasta
$faltando = @()
$total = 0
foreach ($m in [regex]::Matches($x, '<pathurl>file://localhost/([^<]+)</pathurl>')) {
    $p = [uri]::UnescapeDataString($m.Groups[1].Value.Replace('&amp;', '&')) -replace '/', '\'
    $total++
    if (-not (Test-Path -LiteralPath $p)) { $faltando += $p }
}
$faltando = $faltando | Select-Object -Unique
Write-Host ''
Write-Host "XML gerado: $dst"
Write-Host "Arquivos citados no XML: $total"
if ($faltando.Count -eq 0) {
    Write-Host 'OK - todos os arquivos foram encontrados. Importe o XML _CAMINHO_LOCAL no Premiere.' -ForegroundColor Green
} else {
    Write-Host "ATENCAO - $($faltando.Count) arquivo(s) nao encontrado(s):" -ForegroundColor Yellow
    $faltando | ForEach-Object { Write-Host "  $_" }
}
