<#
.SYNOPSIS
  Upravlenie tokenom Lenza API: vypusk, obnovlenie, otzyv.
  Zapusk bez parametrov - skript sam sprosit chto delat'.
.EXAMPLE
  .\lenza-get-token.ps1
.EXAMPLE
  # Neinteraktivno (dlya AI-agentov), v dva vyzova:
  .\lenza-get-token.ps1 -Action send -Email user@example.com
  .\lenza-get-token.ps1 -Action confirm -Email user@example.com -Code 123456
#>
param(
    [string]$BaseUrl = "https://api.lenzaos.com",
    [ValidateSet('menu', 'send', 'confirm')]
    [string]$Action = 'menu',
    [string]$Email,
    [string]$Code,
    [int]$ProfileIndex = 0
)

# Vse stroki skripta - translit ASCII: kodirovka fayla i konsoli ne vazhny.
# UTF-8 na vyvod ostavlen dlya putey i dannyh iz API s kirillicey.
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch {}

function Invoke-Lenza {
    param([string]$Method, [string]$Path, [object]$Body, [string]$AuthToken)
    $headers = @{ "Content-Type" = "application/json; charset=utf-8" }
    if ($AuthToken) { $headers["token"] = $AuthToken }
    $params = @{
        Method      = $Method
        Uri         = "$BaseUrl$Path"
        Headers     = $headers
        ErrorAction = 'Stop'
    }
    if ($Body) { $params.Body = ($Body | ConvertTo-Json -Compress) }
    try {
        return Invoke-RestMethod @params
    } catch {
        $status = $null
        $errText = ""
        if ($_.Exception.Response) {
            $status = [int]$_.Exception.Response.StatusCode
            try {
                $reader = New-Object System.IO.StreamReader($_.Exception.Response.GetResponseStream())
                $errText = $reader.ReadToEnd()
            } catch {}
        }
        if (-not $errText) { $errText = $_.ErrorDetails.Message }
        # Rate limit API ("please wait") - zhdem time_left i povtoryaem odin raz
        if ($errText -match 'LOGIN_0002') {
            $wait = 10
            try { $wait = [int]($errText | ConvertFrom-Json).time_left } catch {}
            Start-Sleep -Seconds ($wait + 1)
            return Invoke-RestMethod @params
        }
        $msg = "Oshibka $Method $Path (HTTP $status): $errText"
        if ($status -eq 401) { $msg += "`nToken nedeystvitelen: otozvan, protuh ili opechatka." }
        Write-Host $msg -ForegroundColor Red
        exit 1
    }
}

function Send-LenzaCode([string]$Email) {
    # VAZHNO: kazhdy vyzov invalidiruet predshedushchiy kod - vyzyvat' tol'ko kogda nuzhen NOVY kod
    Invoke-Lenza -Method POST -Path "/login/code" -Body @{ email = $Email } | Out-Null
    Write-Host "Kod otpravlen na $Email"
}

function Confirm-LenzaCode([string]$Email, [string]$Code) {
    # Vozvrashchaet response s hash_code i spiskom profiley
    $confirm = Invoke-Lenza -Method PUT -Path "/login/code" -Body @{ email = $Email; code = $Code }
    return $confirm.response
}

function Get-PermanentToken([string]$HashCode, [object]$LenzaProfile) {
    $auth = Invoke-Lenza -Method POST -Path "/login/$HashCode/auth?user_hash=$($LenzaProfile.hash)"
    $perm = Invoke-Lenza -Method POST -Path "/login/auth/token" -AuthToken $auth.response.token
    return $perm.response.token
}

function New-LenzaToken {
    # Vypusk postoyannogo tokena: email -> kod -> profil' -> postoyanny token
    $email = Read-Host "Email"
    Send-LenzaCode $email
    $code = Read-Host "Kod iz pis'ma"

    $response = Confirm-LenzaCode $email $code
    $profiles = @($response.profile)
    if (-not $profiles -or $profiles.Count -eq 0) { throw "Net dostupnyh profiley" }

    $lenzaProfile = $profiles[0]
    if ($profiles.Count -gt 1) {
        for ($i = 0; $i -lt $profiles.Count; $i++) {
            Write-Host "[$i] $($profiles[$i].login)@$($profiles[$i].domain) ($($profiles[$i].email))"
        }
        $lenzaProfile = $profiles[[int](Read-Host "Nomer profilya")]
    }
    Write-Host "Profil': $($lenzaProfile.login)@$($lenzaProfile.domain)"

    return Get-PermanentToken $response.hash_code $lenzaProfile
}

# --- Neinteraktivny rezhim (dlya AI-agentov i skriptov) ---
# VAZHNO: send i confirm - razdel'nye vyzovy. Povtorny send invalidiruet
# predshedushchiy kod: posle nego nuzhen kod iz POSLEDNEGO pis'ma.
if ($Action -eq 'send') {
    if (-not $Email) { Write-Host "Parametr -Email obyazatelen" -ForegroundColor Red; exit 1 }
    Send-LenzaCode $Email
    exit 0
}
if ($Action -eq 'confirm') {
    if (-not $Email -or -not $Code) { Write-Host "Parametry -Email i -Code obyazatel'ny" -ForegroundColor Red; exit 1 }
    $response = Confirm-LenzaCode $Email $Code
    $profiles = @($response.profile)
    if (-not $profiles -or $profiles.Count -eq 0) { Write-Host "Net dostupnyh profiley" -ForegroundColor Red; exit 1 }
    if ($ProfileIndex -ge $profiles.Count) {
        Write-Host "-ProfileIndex $ProfileIndex vne diapazona (0..$($profiles.Count - 1))" -ForegroundColor Red; exit 1
    }
    if ($profiles.Count -gt 1) {
        for ($i = 0; $i -lt $profiles.Count; $i++) {
            Write-Host "[$i] $($profiles[$i].login)@$($profiles[$i].domain) ($($profiles[$i].email))"
        }
    }
    $lenzaProfile = $profiles[$ProfileIndex]
    Write-Host "Profil': $($lenzaProfile.login)@$($lenzaProfile.domain)"
    $token = Get-PermanentToken $response.hash_code $lenzaProfile
    Write-Host "`nPostoyanny token:" -ForegroundColor Green
    Write-Host $token
    exit 0
}

# --- Vybor deystviya ---
Write-Host "Chto delaem?"
Write-Host "  1 - Vypustit' novy postoyanny token (email + kod iz pis'ma)"
Write-Host "  2 - Obnovit' token (vypusk novogo + otzyv starogo)"
Write-Host "  3 - Otozvat' token"
$choice = Read-Host "Nomer"

switch ($choice) {

    '1' {
        $token = New-LenzaToken
        Write-Host "`nPostoyanny token:" -ForegroundColor Green
        Write-Host $token
    }

    '2' {
        # Postoyannye tokeny ne obnovlyayutsya i sami sebya ne otzyvayut.
        # Obnovlenie = vypustit' novy + otozvat' stary cherez /login/auth/{hash}.
        # Id starogo nahodim kak raznicu spiskov avtorizaciy "do" i "posle".
        $oldToken = Read-Host "Stary token (Enter - tol'ko vypustit' novy)"
        $idsBefore = @()
        if ($oldToken) {
            $listBefore = Invoke-Lenza -Method GET -Path "/login/auth" -AuthToken $oldToken
            $idsBefore = @($listBefore.response.items | Where-Object { $_.token } | ForEach-Object { $_.id })
        }

        $newToken = New-LenzaToken
        Write-Host "`nNovy postoyanny token:" -ForegroundColor Green
        Write-Host $newToken

        if ($oldToken) {
            $listAfter = Invoke-Lenza -Method GET -Path "/login/auth" -AuthToken $newToken
            $oldIds = @($listAfter.response.items | Where-Object { $_.token -and ($idsBefore -contains $_.id) } | ForEach-Object { $_.id })
            if ($oldIds.Count -eq 1) {
                Invoke-Lenza -Method DELETE -Path "/login/auth/$($oldIds[0])" -AuthToken $newToken | Out-Null
                Write-Host "Stary token otozvan" -ForegroundColor Green
            } else {
                Write-Host "Ne smog odnoznachno opredelit' stary token (postoyannyh tokenov neskol'ko)." -ForegroundColor Yellow
                Write-Host "Otzovi vruchnuyu cherez punkt 3, id-kandidaty: $($oldIds -join ', ')" -ForegroundColor Yellow
            }
        }
    }

    '3' {
        $token = Read-Host "Token (dlya dostupa k spisku avtorizaciy)"
        $list = Invoke-Lenza -Method GET -Path "/login/auth" -AuthToken $token
        Write-Host "Aktivnye avtorizacii:"
        $list.response.items | ForEach-Object {
            $kind = if ($_.token) { "POSTOYANNY TOKEN" } else { "sessiya prilozheniya" }
            $os   = if ($_.os)    { $_.os } else { "?" }
            $when = [DateTimeOffset]::FromUnixTimeSeconds($_.last_online).LocalDateTime
            Write-Host ("  {0}  {1,-18} {2,-12} vhod: {3}" -f $_.id, $kind, $os, $when)
        }
        Write-Host ""
        $hash = Read-Host "Vvedi id avtorizacii dlya otzyva (s pometkoy POSTOYANNY TOKEN - eto integracionny)"
        Invoke-Lenza -Method DELETE -Path "/login/auth/$hash" -AuthToken $token | Out-Null
        Write-Host "Avtorizaciya $hash otozvana" -ForegroundColor Green
    }

    default { Write-Host "Neverny vybor" -ForegroundColor Red }
}
