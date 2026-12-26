#Requires -Version 5.1
<#
Ω NEXUS OMEGA — R52_20 / Bodytwin Symbiose — Operator identity bootstrap
OBJECT=NEXUS_OMEGA_AXIOM_R52_20_OPERATOR_IDENTITY_BOOTSTRAP_20261223_R0
PARENT=70312bb2e7e18d491b26c95ff831151db0d64542
AUTHORITY=OPERATOR_ALEXANDER_EXPLICIT_KEY_GENERATION_AUTHORIZATION
SCOPE=NEXUS_OMEGA_OPERATOR_IDENTITY_ONLY
CLAIM_CEILING=C1_DESCRIPTIVE_ONLY
STATE=GENERATOR_PREPARED_NOT_EXECUTED
Execute interactively as Alexander on the operator-controlled Windows account,
not via Mistral/Vibe, Cursor, unattended CI or cloud. Private key stays in local
CurrentUser certificate store, non-exportable software CNG key, strong key
protection requested. Do not copy/export, upload, log, or give to agents.
Non-exportable software keys do not alone prove exclusive control: use a separate
operator-controlled account inaccessible to automated agents and verify user
confirmation on later real signing. Do not weaken protection silently.
RSA 3072 / SHA-256; X.509 SubjectPublicKeyInfo DER (not full cert or PKCS#1).
Key ID = lowercase SHA256 of exact DER SPKI. Only the three JSON fields go to Mistral.
Authority to generate does NOT authorize installs, actual dispositions, physical
runs, claim changes, calibration adoption, or identity claims. APK signing is separate.
Key identifies operator authority, not biological identity or validity of sensor data.
No secret or public key value is committed by this generator. No network calls.
Existing same-subject certificate is never silently replaced or rotated.
Five-year local certificate lifetime selected; rotation requires explicit
operator review and new public-pin binding, not silent regeneration.
Sources: Microsoft Learn New-SelfSignedCertificate (KeyExportPolicy, KeyProtection);
.NET AsymmetricAlgorithm.ExportSubjectPublicKeyInfo.
Ω
#>
$ErrorActionPreference = 'Stop'
if ($env:OS -ne 'Windows_NT') { throw 'Windows operator workstation required.' }
$subject = 'CN=NEXUS OMEGA R52 Operator'
$friendly = 'NEXUS OMEGA R52 Operator Identity R0'
$store = 'Cert:\CurrentUser\My'
$matches = @(Get-ChildItem -Path $store | Where-Object { $_.Subject -eq $subject })
if ($matches.Count -gt 1) { throw 'Ambiguous operator identity; do not generate or rotate.' }
if ($matches.Count -eq 1) {
    $cert = $matches[0]
    if ($cert.FriendlyName -ne $friendly -or -not $cert.HasPrivateKey -or
        $cert.NotAfter -le (Get-Date) -or $cert.NotBefore -gt (Get-Date)) {
        throw 'Existing certificate has unverified custody/identity or validity; no replacement performed.'
    }
    if ((Read-Host 'Reuse existing NEXUS R52 operator certificate? Type JA') -cne 'JA') {
        throw 'Reuse not confirmed.'
    }
} else {
    $params = @{
        Type = 'Custom'
        Subject = $subject
        FriendlyName = $friendly
        CertStoreLocation = $store
        Provider = 'Microsoft Software Key Storage Provider'
        KeyAlgorithm = 'RSA'
        KeyLength = 3072
        HashAlgorithm = 'SHA256'
        KeyUsage = 'DigitalSignature'
        KeyExportPolicy = 'NonExportable'
        KeyProtection = 'ProtectHigh'
        NotAfter = (Get-Date).AddYears(5)
    }
    $cert = New-SelfSignedCertificate @params
}
if (-not $cert.HasPrivateKey -or $cert.PublicKey.Oid.Value -ne '1.2.840.113549.1.1.1') {
    throw 'Expected RSA certificate with local private key.'
}
$rsa = [System.Security.Cryptography.X509Certificates.RSACertificateExtensions]::GetRSAPublicKey($cert)
try {
    if ($rsa.KeySize -ne 3072) { throw 'Unexpected RSA key size; no public handoff.' }
    # PowerShell 5.1: certificate RSA BIT STRING contains DER RSAPublicKey;
    # wrap with RSA AlgorithmIdentifier to form SPKI.
    function Get-DerLength([int]$n) {
        if ($n -lt 128) { return ,([byte[]]@($n)) }
        if ($n -le 255) { return ,([byte[]]@(0x81,$n)) }
        if ($n -le 65535) { return ,([byte[]]@(0x82,($n -shr 8),($n -band 255))) }
        throw 'Unexpected DER length.'
    }
    function New-DerTlv([byte]$tag,[byte[]]$value) {
        return ,([byte[]](@($tag) + (Get-DerLength $value.Length) + $value))
    }
    [byte[]]$algorithmId = @(0x30,0x0d,0x06,0x09,0x2a,0x86,0x48,0x86,0xf7,0x0d,0x01,0x01,0x01,0x05,0x00)
    [byte[]]$rsaDer = $cert.PublicKey.EncodedKeyValue.RawData
    if ($rsaDer[0] -ne 0x30) { throw 'Unexpected RSA public-key encoding.' }
    [byte[]]$bitString = New-DerTlv 0x03 ([byte[]](@(0) + $rsaDer))
    [byte[]]$spki = New-DerTlv 0x30 ([byte[]]($algorithmId + $bitString))
    # Cross-check against native .NET SPKI export when available.
    if ($null -ne $rsa.PSObject.Methods['ExportSubjectPublicKeyInfo']) {
        [byte[]]$native = $rsa.ExportSubjectPublicKeyInfo()
        if ([Convert]::ToBase64String($native) -cne [Convert]::ToBase64String($spki)) {
            throw 'SPKI encoding disagreement.'
        }
    }
    $sha = [System.Security.Cryptography.SHA256]::Create()
    try { $keyId = [BitConverter]::ToString($sha.ComputeHash($spki)).Replace('-','').ToLowerInvariant() }
    finally { $sha.Dispose() }
    [ordered]@{
        r52OperatorPublicKeyBase64 = [Convert]::ToBase64String($spki)
        r52OperatorKeyId = $keyId
        r52OperatorPublicKeyAlgorithm = 'RSA'
    } | ConvertTo-Json -Compress
} finally {
    $rsa.Dispose()
}
