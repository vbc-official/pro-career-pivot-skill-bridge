<#
.SYNOPSIS
PowerShell runner for standalone skill repository pro-career-pivot-skill-bridge.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pro-career-pivot-skill-bridge'
)

$ErrorActionPreference = 'Stop'
$SkillId = '496'
$SkillSlug = 'pro-career-pivot-skill-bridge'
$RepoUrl = 'https://github.com/vbc-official/pro-career-pivot-skill-bridge.git'

$RequiredInputs = @(
    @{ Field = 'Current Role & Industry'; Detail = 'Years of experience, core responsibilities, and strongest domain knowledge.' },
    @{ Field = 'Target Role & Industry'; Detail = 'Desired next role(s) and why it appeals (autonomy, pay, impact, lifestyle).' },
    @{ Field = 'Constraints & Runway'; Detail = 'Financial runway, acceptable pay band during transition, and weekly upskilling hours.' },
    @{ Field = 'Existing Assets'; Detail = 'Current employer flexibility (internal transfer option), network ties, and existing technical/soft skills.' }
)
$Checklist = @(
    'Transferable Skills & Gap Analysis matrix.',
    '1-2 scoped Bridge Project briefs with deliverables.',
    '60-second Pivot Narrative (''Why Now & Why Me'') script.',
    '90-day phased transition roadmap (Validation -> Build -> Outreach).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Mapping Transferable Skills for a Structured Career Pivot'
            Category = 'Career, Productivity & Creator'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
