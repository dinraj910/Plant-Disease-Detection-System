# Cleanup Script - Remove old and temporary files
# Run this after training is complete

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  🧹 CLEANUP SCRIPT" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

$filesToDelete = @(
    "best_model.keras",
    "create_model.py",
    "check_model.py",
    "quick_retrain.py",
    "plant_diseases_detection.py"
)

Write-Host "Files to be deleted:" -ForegroundColor Yellow
foreach ($file in $filesToDelete) {
    if (Test-Path $file) {
        Write-Host "  ❌ $file" -ForegroundColor Red
    } else {
        Write-Host "  ⏭️  $file (not found)" -ForegroundColor Gray
    }
}

Write-Host "`n⚠️  WARNING: This will permanently delete the files above!" -ForegroundColor Yellow
$confirmation = Read-Host "`nProceed with cleanup? (yes/no)"

if ($confirmation -eq "yes") {
    Write-Host "`n🧹 Cleaning up..." -ForegroundColor Cyan
    
    foreach ($file in $filesToDelete) {
        if (Test-Path $file) {
            Remove-Item $file -Force
            Write-Host "  ✅ Deleted: $file" -ForegroundColor Green
        }
    }
    
    Write-Host "`n✅ Cleanup completed successfully!" -ForegroundColor Green
    Write-Host "`n📦 Remaining files:" -ForegroundColor Cyan
    Write-Host "  ✅ Plant_Disease_Training_Professional.ipynb" -ForegroundColor Green
    Write-Host "  ✅ app_clean.py" -ForegroundColor Green
    Write-Host "  ✅ README.md" -ForegroundColor Green
    Write-Host "  ✅ templates/" -ForegroundColor Green
    Write-Host "  ✅ static/" -ForegroundColor Green
    
    if (Test-Path "plant_disease_model.keras") {
        Write-Host "  ✅ plant_disease_model.keras (trained model)" -ForegroundColor Green
    } else {
        Write-Host "  ⚠️  plant_disease_model.keras (not yet trained)" -ForegroundColor Yellow
    }
    
} else {
    Write-Host "`n❌ Cleanup cancelled" -ForegroundColor Red
}

Write-Host "`n========================================`n" -ForegroundColor Cyan
