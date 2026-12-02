$ErrorActionPreference = 'Stop'
if ([Runtime.InteropServices.RuntimeInformation]::OSArchitecture -ne 'X64') { throw 'Windows x64 is required.' }
$tag = 'v6.0.0'
$base = "https://github.com/Gald3r-Labs/gald3r/releases/download/$tag"
$zip = "gald3r-$($tag.Substring(1))-windows-amd64.zip"
$helper = 'gald3r-install-windows.py'
$stage = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $stage | Out-Null
try {
    Invoke-WebRequest "$base/SHA256SUMS" -OutFile "$stage/SHA256SUMS" -UseBasicParsing
    foreach ($name in @($zip, $helper)) {
        $pattern = '^([0-9a-f]{64})  ' + [regex]::Escape($name) + '$'
        $rows = @(Get-Content "$stage/SHA256SUMS" | Where-Object { $_ -cmatch $pattern })
        if ($rows.Count -ne 1) { throw "Missing or duplicate digest for $name" }
        Invoke-WebRequest "$base/$name" -OutFile "$stage/$name" -UseBasicParsing
        $digest = (Get-FileHash "$stage/$name" -Algorithm SHA256).Hash
        if ($digest -ne $rows[0].Substring(0,64)) { throw "Digest mismatch for $name" }
        if ($name -eq $zip) { $archiveDigest = $digest.ToLowerInvariant() }
    }
    python -c "import sys; sys.exit(sys.version_info < (3, 12))"
    if ($LASTEXITCODE -ne 0) { throw 'Install Python 3.12 or later first.' }
    python "$stage/$helper" --file "$stage/$zip" --sha256 $archiveDigest
    if ($LASTEXITCODE -ne 0) { throw 'Windows installation failed.' }
} finally {
    Remove-Item -LiteralPath $stage -Recurse -Force
}
