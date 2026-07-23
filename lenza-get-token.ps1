<#
.SYNOPSIS
  Управление токеном Lenza API: выпуск, обновление, отзыв.
  Запуск без параметров — скрипт сам спросит что делать.
.EXAMPLE
  .\lenza-get-token.ps1
#>
param(
    [string]$BaseUrl = "https://api.lenzaos.com"
)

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
        $msg = "Ошибка $Method $Path (HTTP $status): $errText"
        if ($status -eq 401) { $msg += "`nТокен недействителен: отозван, протух или опечатка." }
        Write-Host $msg -ForegroundColor Red
        exit 1
    }
}

function New-LenzaToken {
    # Выпуск постоянного токена: email -> код -> профиль -> постоянный токен
    $email = Read-Host "Email"
    Invoke-Lenza -Method POST -Path "/login/code" -Body @{ email = $email } | Out-Null
    Write-Host "Код отправлен на $email"
    $code = Read-Host "Код из письма"

    $confirm = Invoke-Lenza -Method PUT -Path "/login/code" -Body @{ email = $email; code = $code }
    $hashCode = $confirm.response.hash_code
    $profiles = $confirm.response.profile
    if (-not $profiles -or $profiles.Count -eq 0) { throw "Нет доступных профилей" }

    $lenzaProfile = $profiles[0]
    if ($profiles.Count -gt 1) {
        for ($i = 0; $i -lt $profiles.Count; $i++) {
            Write-Host "[$i] $($profiles[$i].login)@$($profiles[$i].domain) ($($profiles[$i].email))"
        }
        $lenzaProfile = $profiles[[int](Read-Host "Номер профиля")]
    }
    Write-Host "Профиль: $($lenzaProfile.login)@$($lenzaProfile.domain)"

    $auth = Invoke-Lenza -Method POST -Path "/login/$hashCode/auth?user_hash=$($lenzaProfile.hash)"
    $perm = Invoke-Lenza -Method POST -Path "/login/auth/token" -AuthToken $auth.response.token
    return $perm.response.token
}

# --- Выбор действия ---
Write-Host "Что делаем?"
Write-Host "  1 - Выпустить новый постоянный токен (email + код из письма)"
Write-Host "  2 - Обновить токен (выпуск нового + отзыв старого)"
Write-Host "  3 - Отозвать токен"
$choice = Read-Host "Номер"

switch ($choice) {

    '1' {
        $token = New-LenzaToken
        Write-Host "`nПостоянный токен:" -ForegroundColor Green
        Write-Host $token
    }

    '2' {
        # Постоянные токены не обновляются и сами себя не отзывают.
        # Обновление = выпустить новый + отозвать старый через /login/auth/{hash}.
        # Id старого находим как разницу списков авторизаций "до" и "после".
        $oldToken = Read-Host "Старый токен (Enter - только выпустить новый)"
        $idsBefore = @()
        if ($oldToken) {
            $listBefore = Invoke-Lenza -Method GET -Path "/login/auth" -AuthToken $oldToken
            $idsBefore = @($listBefore.response.items | Where-Object { $_.token } | ForEach-Object { $_.id })
        }

        $newToken = New-LenzaToken
        Write-Host "`nНовый постоянный токен:" -ForegroundColor Green
        Write-Host $newToken

        if ($oldToken) {
            $listAfter = Invoke-Lenza -Method GET -Path "/login/auth" -AuthToken $newToken
            $oldIds = @($listAfter.response.items | Where-Object { $_.token -and ($idsBefore -contains $_.id) } | ForEach-Object { $_.id })
            if ($oldIds.Count -eq 1) {
                Invoke-Lenza -Method DELETE -Path "/login/auth/$($oldIds[0])" -AuthToken $newToken | Out-Null
                Write-Host "Старый токен отозван" -ForegroundColor Green
            } else {
                Write-Host "Не смог однозначно определить старый токен (постоянных токенов несколько)." -ForegroundColor Yellow
                Write-Host "Отзови вручную через пункт 3, id-кандидаты: $($oldIds -join ', ')" -ForegroundColor Yellow
            }
        }
    }

    '3' {
        $token = Read-Host "Токен (для доступа к списку авторизаций)"
        $list = Invoke-Lenza -Method GET -Path "/login/auth" -AuthToken $token
        Write-Host "Активные авторизации:"
        $list.response.items | ForEach-Object {
            $kind = if ($_.token) { "ПОСТОЯННЫЙ ТОКЕН" } else { "сессия приложения" }
            $os   = if ($_.os)    { $_.os } else { "?" }
            $when = [DateTimeOffset]::FromUnixTimeSeconds($_.last_online).LocalDateTime
            Write-Host ("  {0}  {1,-18} {2,-12} вход: {3}" -f $_.id, $kind, $os, $when)
        }
        Write-Host ""
        $hash = Read-Host "Введи id авторизации для отзыва (с пометкой ПОСТОЯННЫЙ ТОКЕН - это интеграционный)"
        Invoke-Lenza -Method DELETE -Path "/login/auth/$hash" -AuthToken $token | Out-Null
        Write-Host "Авторизация $hash отозвана" -ForegroundColor Green
    }

    default { Write-Host "Неверный выбор" -ForegroundColor Red }
}
