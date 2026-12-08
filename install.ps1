$ErrorActionPreference = 'Stop'
if ([Runtime.InteropServices.RuntimeInformation]::OSArchitecture -ne 'X64') { throw 'Windows x64 is required.' }
$tag = 'v6.1.182'
$base = "https://github.com/Gald3r-Labs/gald3r/releases/download/$tag"
$msi = "gald3r-$($tag.Substring(1))-windows-amd64.msi"

$stage = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $stage | Out-Null
try {
    Invoke-WebRequest "$base/SHA256SUMS" -OutFile "$stage/SHA256SUMS" -UseBasicParsing

    $pattern = '^([0-9a-f]{64})  ' + [regex]::Escape($msi) + '$'
    $rows = @(Get-Content "$stage/SHA256SUMS" | Where-Object { $_ -cmatch $pattern })
    if ($rows.Count -ne 1) { throw "Missing or duplicate digest for $msi" }
    Invoke-WebRequest "$base/$msi" -OutFile "$stage/$msi" -UseBasicParsing
    $digest = (Get-FileHash "$stage/$msi" -Algorithm SHA256).Hash
    if ($digest -ne $rows[0].Substring(0,64)) { throw "Digest mismatch for $msi" }
    $signature = Get-AuthenticodeSignature -LiteralPath "$stage/$msi"
    if ($signature.Status -ne 'Valid' -or $signature.SignerCertificate.GetNameInfo('SimpleName', $false) -ne 'Gald3r Labs LLC') {
        throw 'The installer does not have a valid Gald3r Labs LLC signature.'
    }
    $result = Start-Process -FilePath msiexec.exe -ArgumentList @('/i', ('"{0}"' -f "$stage/$msi")) -Wait -PassThru
    if ($result.ExitCode -notin @(0, 3010)) { throw "Windows Installer exited $($result.ExitCode)." }
} finally {
    Remove-Item -LiteralPath $stage -Recurse -Force
}
